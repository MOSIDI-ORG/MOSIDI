import psycopg2
from psycopg2 import sql

from os import getenv

dbConfig = {
    'host': getenv('POSTGRES_HOST', 'localhost'),
    'port': getenv('POSTGRES_PORT', 5432),
    'dbname': getenv('POSTGRES_DB', 'brandenburg'),
    'user': getenv('POSTGRES_USER', 'postgres'),
    'password': getenv('POSTGRES_PASSWORD', '1234')
}

def connect():
    
    return psycopg2.connect(
    host=dbConfig['host'],
    port=dbConfig['port'], 
    dbname=dbConfig['dbname'], 
    user=dbConfig['user'], 
    password=dbConfig['password'])

def get_home_data():
    conn = connect()
    cur = conn.cursor()
    cur.execute(r"""
        WITH table_specification AS (
    SELECT 
        c.relname AS table_name,  -- Convert table names to lowercase
        regexp_replace(
            regexp_replace(format_type(a.atttypid, a.atttypmod),'[0-9\(\)]+','', 'g'),
            'geometry|,',
            '',
            'g'
        ) AS data_type
    FROM 
        pg_class c
    JOIN 
        pg_namespace n ON c.relnamespace = n.oid
    JOIN 
        pg_attribute a ON c.oid = a.attrelid
    WHERE 
        n.nspname = 'public'  -- Filter schema
    AND 
        format_type(a.atttypid, a.atttypmod) LIKE 'geometry%'
),
metadata AS (
    SELECT table_name AS table_name, details -- Make metadata table names lowercase as well
    FROM metadata
)
SELECT 
    ts.table_name, ts.data_type, m.details
FROM 
    table_specification ts
LEFT JOIN 
    metadata m ON ts.table_name = m.table_name 
WHERE 
    length(ts.data_type) > 0;
"""
    )
    data = cur.fetchall()
    cur.close()
    conn.close()
    return data

def get_indicator_list():
    conn = connect()
    cur = conn.cursor()
    cur.execute(""" 
        SELECT json_agg(
            jsonb_build_object(
                'indikator', indikator,
                'source', source,
                'granularity', granularity
            )
        )
        FROM (
            SELECT DISTINCT indikator, source, granularity
                FROM dashboard_data_de
        ) subquery;
       """
    )
    indicators = cur.fetchall()[0][0]
    cur.close()
    conn.close()
    return indicators

def get_indicator_data(indicator, granularity):
    conn = connect()
    cur = conn.cursor()
    query = sql.SQL("""
        SELECT  json_agg(
            json_build_object(
                'kennziffer', kennziffer,
                'wert', wert,
                'zeitbezug', zeitbezug
                )
            ) 
        FROM dashboard_data_de
        WHERE indikator = {indicator_name} and granularity = {granul_level}
    """).format(
        indicator_name=sql.Literal(indicator),
        granul_level=sql.Literal(granularity)
    )
    cur.execute(query)
    
    
    #cur.execute(""" select zeit_wert_array from dashboard_data_de where indikator = '%s'; """ % (indicator,))

    data = cur.fetchall()

    query2 = sql.SQL(
        """SELECT json_agg(row_to_json(d)) 
        FROM (
            SELECT *
            FROM dashboard_data_metadata 
            WHERE kurzname = {indicator_name}
        ) d; """
    ).format(indicator_name=sql.Literal(indicator))
    cur.execute(query2)
    
    metadata = cur.fetchall()[0][0]

    query3 = sql.SQL(

    """
                SELECT json_agg(distinct zeitbezug) from dashboard_data_de 
                where indikator = {indicator_name} and granularity = {granul_level}; """
    ).format(
        indicator_name=sql.Literal(indicator),
        granul_level=sql.Literal(granularity)
    )
    cur.execute(query3)
    
    availabeYears = cur.fetchall()
    
    cur.close()
    conn.close()
    return {'indicator': data, 'availabeYears': availabeYears}

def get_geojson_data(tablename):
    query = sql.SQL("""
        SELECT json_build_object(
            'type', 'FeatureCollection',
            'features', COALESCE(
                json_agg(
                    json_build_object(
                        'type', 'Feature',
                        'geometry', ST_AsGeoJSON(t.geom)::json,
                        'properties', to_jsonb(t) - 'geom'
                    )
                ),
                '[]'::json
            )
        )
        FROM {table} AS t;
    """).format(
        table=sql.Identifier("public", tablename)
    )

    conn = connect()
    try:
        with conn.cursor() as cur:
            cur.execute(query)
            return cur.fetchone()[0]
    finally:
        conn.close()

def get_layer_extent(tablename):
    query = sql.SQL("""
        SELECT json_build_object(
            'x-min', MIN(ST_XMin(geom)),
            'y-min', MIN(ST_YMin(geom)),
            'x-max', MAX(ST_XMax(geom)),
            'y-max', MAX(ST_YMax(geom))
        )
        FROM {table};
    """).format(
        table=sql.Identifier("public", tablename)
    )

    conn = connect()
    try:
        with conn.cursor() as cur:
            cur.execute(query)
            return cur.fetchone()[0]
    finally:
        conn.close()

def get_layer_column_names(tablename):
    query = """
        SELECT COALESCE(json_agg(column_name), '[]'::json)
        FROM information_schema.columns
        WHERE table_schema = %s
          AND table_name = %s
          AND column_name NOT IN ('geom', 'geometry');
    """

    conn = connect()
    try:
        with conn.cursor() as cur:
            cur.execute(query, ("public", tablename))
            return cur.fetchone()[0]
    finally:
        conn.close()

def create_hexagon_function(tablename):
    conn = connect()
    cur = conn.cursor()
  
    # Define function name as "tablename hexagon"
    function_name = f"{tablename} hexagon"

    # Construct the SQL command with placeholders for safer formatting
    query = sql.SQL("""
    CREATE OR REPLACE FUNCTION public.{function_name}(z integer, x integer, y integer, step integer default 6)
    RETURNS bytea
    AS $$
    DECLARE
        result bytea;
    BEGIN
        WITH
        bounds AS (
            SELECT ST_TileEnvelope(z, x, y) AS geom
        ),
        rows AS (
            SELECT Count(p.*) AS point_count, h.i, h.j, h.geom
            FROM TileHexagons(z, x, y, step) h
            JOIN {table_name} p
            ON ST_Intersects(p.geom, ST_Transform(h.geom, 4326))
            GROUP BY h.i, h.j, h.geom
        ),
        mvt AS (
            SELECT ST_AsMVTGeom(rows.geom, bounds.geom) AS geom,
                   rows.point_count, ntile(5) over (order by rows.point_count) as quantile
            FROM rows, bounds
        )
        SELECT ST_AsMVT(mvt, 'default')
        INTO result
        FROM mvt;

        RETURN result;
    END;
    $$ LANGUAGE plpgsql
    STABLE
    STRICT
    PARALLEL SAFE;

    COMMENT ON FUNCTION public.{function_name} IS 'Hex summary of point count in each hexagon. Step parameter determines how many hexes (2^step) to generate per tile.';
    """).format(
        function_name=sql.Identifier(function_name),
        table_name=sql.Identifier(tablename)
    )

    # Execute the formatted query
    cur.execute(query)
    conn.commit()

    cur.close()
    conn.close()

def get_distinct_values_per_column_name(columnName, tableName):
    query = sql.SQL("""
        SELECT DISTINCT {column}
        FROM {table}
        LIMIT %s;
    """).format(
        column=sql.Identifier(columnName),
        table=sql.Identifier("public", tableName),
    )

    conn = connect()
    try:
        with conn.cursor() as cur:
            cur.execute(query, (101,))
            values = [row[0] for row in cur.fetchall()]

            if len(values) > 100:
                return "too many rows to be categorized: more than 100"

            return values
    finally:
        conn.close()

def get_numerical_column_names_for_classification(tableName):
    query = """
        SELECT COALESCE(
            json_agg(
                json_build_object(
                    'column_name', column_name,
                    'data_type', data_type
                )
            ),
            '[]'::json
        )
        FROM information_schema.columns
        WHERE table_schema = %s
          AND table_name = %s
          AND data_type IN (
              'integer', 'bigint', 'smallint',
              'numeric', 'decimal', 'real', 'double precision'
          )
          AND column_name != 'id';
    """

    conn = connect()
    try:
        with conn.cursor() as cur:
            cur.execute(query, ("public", tableName))
            return cur.fetchone()[0]
    finally:
        conn.close()

def fetch_column_values_from_db(columnName, tableName):
    query = sql.SQL("""
        SELECT {column}
        FROM {table};
    """).format(
        column=sql.Identifier(columnName),
        table=sql.Identifier("public", tableName),
    )

    conn = connect()
    try:
        with conn.cursor() as cur:
            cur.execute(query)
            return [row[0] for row in cur.fetchall()]
    finally:
        conn.close()

def get_table_metadata_from_db():
    conn = connect()
    cur = conn.cursor()
    
    cur.execute("""
        SELECT json_agg(row_to_json(d)) 
        FROM (
            -- Non-dashboard indicators: return as-is
            SELECT *
            FROM table_metadata
            WHERE geometry_type IS NOT NULL
              AND dct_catalog_publisher NOT IN (SELECT DISTINCT source FROM source_granularities)
            
            UNION ALL
            
            -- Dashboard indicators: one row per source/granularity
            SELECT 
                m.dct_title,
                m.dct_description,
                m.dct_catalog_title,
                m.dct_catalog_description,
                m.dct_catalog_publisher,
                m.dct_accessurl,
                m.dct_license,
                m.dct_identifier,
                m.dcatde_contributorid,
                m.dct_distribution,
                m.dct_language,
                m.dct_bbox,
                m.dct_centroid,
                m.geometry_type,
                d.granularity as dcatde_politicalgeocodingleveluri,
                m.dcatde_politicalgeocodinguri,
                m.dcatde_geocodingtext,
                m.dct_modified,
                m.dct_issued,
                m.dct_accrualperiodicity,
                m.dct_temporal_startdata,
                m.dct_temporal_enddate,
                m.table_name,
                m.details,
                m.imported,
                m.dct_type,
                m.legend_url,
                m.dcat_ap_id,
                m.dcat_ap_title
            FROM table_metadata m
            INNER JOIN source_granularities d ON m.dct_title = d.indikator
                                             AND m.dct_catalog_publisher = d.source
            WHERE m.geometry_type IS NOT NULL
        ) d
    """)
    
    data = cur.fetchall()[0][0]
    cur.close()
    conn.close()
    return data

def get_external_wms_layers_from_db():
    conn = connect()
    cur = conn.cursor()
    cur.execute("""SELECT json_agg(row_to_json(d)) 
        FROM (
            SELECT *
            FROM external_wms_sources 
            
    ) d; """ )
    data = cur.fetchall()[0][0]
    cur.close()
    conn.close()
    return data

def get_geojson_instance(tablename, featureId):
    conn = connect()
    cur = conn.cursor()
  
    query = sql.SQL("""
        SELECT json_build_object(
            'type', 'FeatureCollection',
            'features', json_agg(
                json_build_object(
                    'type', 'Feature',
                    'geometry', ST_AsGeoJSON(t.geom)::json,
                    'properties', to_jsonb(t) - 'geom'
                )
            )
        )
        FROM {table} as t 
        WHERE t.nationalco = {feature_id};
    """).format(
        table=sql.Identifier(tablename),
        feature_id=sql.Literal(featureId)
    )

    cur.execute(query)
    user = cur.fetchall()[0][0]
    cur.close()
    conn.close()
    return user

def get_ternary_data_from_db(ind1, zeit1, ind2, zeit2, ind3, zeit3, gran):
    conn = connect()
    cur = conn.cursor()

    cur.execute("""
        SELECT * FROM get_ternary_data(%s, %s, %s, %s, %s, %s, %s)
    """, (ind1, zeit1, ind2, zeit2, ind3, zeit3, gran))

    rows = cur.fetchall()
    cur.close()
    conn.close()
    return rows

