<template>
 <v-card class="polygon-style-ui mx-auto">
   
    <div  class="text-body-2 font-weight-bold mb-1 mt-4" style="text-align: left;margin-left: 15px;">{{ $t('cartography.polygon.style') }}</div>
        <div >
            <v-container  >
                <v-row no-gutters style="text-align: left;" >
            
                    <v-col cols="12" sm="4" class=" mt-3">
                        <p class="v-label" >{{ $t('cartography.polygon.type') }}</p>
                    </v-col>
                    <v-col cols="12"  sm="8" >
                    
                        <v-autocomplete
                                :items="polygonStyles"
                                label="style"
                                density="compact"
                                variant="solo"
                                hide-details
                                :menu-props="{ 'max-height': '200', 'max-width': '300'}"
                                item-value="name"
                                item-title="name"
                                v-model="addedPolygonLayersStyles[polygonLayerSpecification.name].selectedPolygonStyle"
                        > 

                            
                            <template v-slot:item="{ props, item }">
                            
                                <v-list-item
                                    prepend-avatar= 'polygon.png'
                                    v-bind="props"
                                    @click=addAssociatedLayer(item.title) 
                                >
                                    
                                </v-list-item>
                            </template>
                        </v-autocomplete>
                    </v-col>
                </v-row>
            </v-container>
        </div>
        
    <v-container v-if="addedPolygonLayersStyles[polygonLayerSpecification.name].selectedPolygonStyle=='Simple'">
        <v-divider  class="mt-0"></v-divider>
            <div class="text-body-2 font-weight-bold mb-1" style="text-align: left;">{{ $t('cartography.polygon.fill.fill') }}</div>
        
            <v-row no-gutters  style="text-align: left;" class="d-flex justify-center align-center mt-4">
                <v-col cols="12" sm="4" class=" " >
                    <div class="v-label" >{{ $t('cartography.polygon.fill.opacity') }}</div>
                </v-col>
                <v-col cols="12" sm="8" >
            
                    <v-slider
                        min="0"
                        max="1"
                        step="0.05"
                        hide-details
                        tick-size="4"
                        :thumb-size="12"
                        color="#54B8C4"
                        track-color="#000000"
                        thumb-color="black"
                        v-model="addedPolygonLayersStyles[polygonLayerSpecification.name]['fill-opacity']"
                        @update:modelValue="changePolygonFillOpacity"
                        thumb-label
                    >
                    </v-slider>

                </v-col>
            </v-row>
            <v-row no-gutters style="text-align: left;" >
                <v-col cols="12" sm="2" class=" ">
                    <div class="v-label" >{{ $t('cartography.polygon.fill.fill-color') }}</div>
                </v-col>
                <v-col cols="12" sm="8" class="d-flex justify-center align-center">
                    <v-menu :close-on-content-click="false"  location="start">
                        <template v-slot:activator="{ props }">
                            <div 
                                class="color-strip ml-0"
                                v-bind="props"
                                :style="{ backgroundColor: addedPolygonLayersStyles[polygonLayerSpecification.name]['fill-color'], cursor:'pointer' }"
                            ></div>
                        </template>
                        <v-card>
                            <v-card-title>
                                {{ $t('cartography.polygon.fill.fill-color') }}
                            </v-card-title>
                            <v-card-item>
                            
                            <v-color-picker
                                dot-size="13"
                                swatches-max-height="100"
                                v-model="addedPolygonLayersStyles[polygonLayerSpecification.name]['fill-color']"
                                @update:modelValue="changeFillColor"
                                :swatches="colorRecommendation"
                                show-swatches
                                elevation="0"
                            ></v-color-picker>
                        </v-card-item>
                        </v-card>
                    </v-menu>
                    <span class="ml-1 mb-1">{{ addedPolygonLayersStyles[polygonLayerSpecification.name]['fill-color'] }}</span>
                
                </v-col>

            </v-row>
            <v-row no-gutters style="text-align: left;" >
                <v-col cols="12" sm="2" class=" ">
                    <div class="v-label" >{{ $t('cartography.polygon.fill.outline-color') }}</div>
                </v-col>
                <v-col cols="12" sm="8" class="d-flex justify-center align-center">
                    <v-menu :close-on-content-click="false"  location="start">
                        <template v-slot:activator="{ props }">
                            <div
                                class="color-strip ml-2"
                                v-bind="props"
                                :style="{ backgroundColor: addedPolygonLayersStyles[polygonLayerSpecification.name]['fill-outline-color'], cursor:'pointer' }"
                            ></div>
                        </template>
                        <v-card>
                            <v-card-title>
                                {{ $t('cartography.polygon.fill.outline-color') }}
                            </v-card-title>
                            <v-card-item>
                            
                            <v-color-picker
                                dot-size="13"
                                swatches-max-height="100"
                                v-model="addedPolygonLayersStyles[polygonLayerSpecification.name]['fill-outline-color']"
                                @update:modelValue="changeFillOutlineColor"
                                :swatches="colorRecommendation"
                                show-swatches
                                elevation="0"
                            ></v-color-picker>
                        </v-card-item>
                        </v-card>
                    </v-menu>
                    <span class="ml-1 mb-1">{{ addedPolygonLayersStyles[polygonLayerSpecification.name]['fill-outline-color'] }}</span>
                
                </v-col>

            </v-row>

            
    </v-container>
    <v-container v-if="addedPolygonLayersStyles[polygonLayerSpecification.name].selectedPolygonStyle=='Categorized'">
        <v-divider  class="mt-0"></v-divider>
        <v-row no-gutters class="text-body-2 font-weight-bold mb-1" style="text-align: left">
            <v-col cols="12" sm="4" class="">
                <p class="text-body-2 font-weight-bold mb-1" >{{ $t('cartography.polygon.categorized.category') }}</p>
            </v-col>
            
        </v-row>
        <v-row no-gutters style="text-align: left;" >
        
            <v-col cols="12" sm="4" class=" mt-3">
                <div class="v-label" >{{ $t('cartography.polygon.categorized.value') }}</div>
            </v-col>
            <v-col cols="12"  sm="8" >
                <v-select
                    label="Select"
                    :items="addedPolygonLayersStyles[polygonLayerSpecification.name].columnNames"
                    v-model="addedPolygonLayersStyles[polygonLayerSpecification.name].selectedCategoryColumn"
                    @update:modelValue="categorizeLayer()"
                    density="compact"
                    variant="solo"
                    hide-details
                    prepend-avatar= 'point.png'
                ></v-select>
                
            </v-col>
        </v-row>
        <div style="max-height: 200px; overflow-y: scroll;" class="mt-4" v-if="Array.isArray(addedPolygonLayersStyles[polygonLayerSpecification.name]['categorizedStyle']['fill-color'])">

       
            <v-row no-gutters style="text-align: left;" v-for="(item, i) in addedPolygonLayersStyles[polygonLayerSpecification.name]['categorizedStyle']['fill-color']" :key="i">



                <template v-if="i > 1 && i % 2 === 0">
                    <v-col cols="12" sm="6">
                        <div class="v-label" style="text-align: left;">
                            <div class="text-overflow-ellipsis" >{{ item }}</div>
                        </div>
                            
                    </v-col>
                    <v-col cols="12" sm="2" class="d-flex justify-center align-center">
                        <v-menu :close-on-content-click="false"  location="start">
                            <template v-slot:activator="{ props }">
                                <div 
                                    class="color-strip ml-0"
                                    v-bind="props"
                                    :style="{ backgroundColor:addedPolygonLayersStyles[polygonLayerSpecification.name]['categorizedStyle']['fill-color'][i + 1], cursor:'pointer' }"
                                ></div>
                            </template>
                            <v-card>
                                <v-card-title>
                                    {{ $t('cartography.polygon.categorized.color') }}
                                </v-card-title>
                                <v-card-item>
                                
                                <v-color-picker
                                    dot-size="13"
                                    swatches-max-height="100"
                                    :swatches="colorRecommendation"
                                    v-model="addedPolygonLayersStyles[polygonLayerSpecification.name]['categorizedStyle']['fill-color'][i + 1]"
                                    @update:modelValue="changeCategoryColorInstance(item, i)"
                                    show-swatches
                                    elevation="0"
                                ></v-color-picker>
                            </v-card-item>
                            </v-card>
                        </v-menu>
                    
                    
                    </v-col>
                    <v-col cols="12" sm="4">
                        <span class="ml-1 mb-1">{{ addedPolygonLayersStyles[polygonLayerSpecification.name]['categorizedStyle']['fill-color'][i + 1] }}</span>

                    </v-col>
                </template>
            </v-row>
        </div>
        
    </v-container>
    <v-container v-if="addedPolygonLayersStyles[polygonLayerSpecification.name].selectedPolygonStyle=='Graduated'">
        <v-divider class="mt-0"></v-divider>
        
        <v-row no-gutters class="text-body-2 font-weight-bold mb-1" style="text-align: left">
            <v-col cols="12" sm="4">
                <p class="text-body-2 font-weight-bold mb-1">{{ $t('cartography.polygon.categorized.category') }}</p>
            </v-col>
        </v-row>

        <v-row no-gutters style="text-align: left;" class="align-center">
            <v-col cols="12" sm="4" class="mt-3">
                <div class="v-label">{{ $t('cartography.polygon.categorized.value') }}</div>
            </v-col>
            <v-col cols="12" sm="8">
                <v-select
                    label="Select"
                    :items="addedPolygonLayersStyles[polygonLayerSpecification.name].columnNames"
                    v-model="addedPolygonLayersStyles[polygonLayerSpecification.name].selectedGraduatedColumn"
                    @update:modelValue="classifyLayer()"
                    density="compact"
                    variant="solo"
                    hide-details
                    prepend-avatar="point.png"
                ></v-select>
            </v-col>
        </v-row>

        <v-row 
           no-gutters style="text-align: left;" class="align-center mt-3"
            v-if="Array.isArray(addedPolygonLayersStyles[polygonLayerSpecification.name]['graduatedStyle']['fill-color'])"
        >
            <!-- Empty column to match the 'Value' label width -->
            <v-col cols="12" sm="2">
                <div class="v-label">palette</div>
            </v-col>
            
            <v-col cols="12" sm="10">
                <v-menu :close-on-content-click="true" location="bottom">
                    <!-- Activator = the current legend -->
                    <template v-slot:activator="{ props }">
                   <div
                        v-bind="props"
                        style="
                        display: flex;
                        flex-wrap: nowrap;
                        align-items: flex-start;
                        justify-content: flex-end;   /* ← forces the whole strip to the right */
                        gap: 0;
                        width: 100%;                 /* important so flex-end has space to work */
                        overflow-x: auto;
                        cursor: pointer;
                        "
                    >
                        <div
                        v-for="(interval, idx) in addedPolygonLayersStyles[polygonLayerSpecification.name].graduatedIntervals.intervals"
                        :key="idx"
                        style="
                            display: flex;
                            flex-direction: column;
                            align-items: center;
                            min-width: 52px;
                        "
                        >
                        <!-- color bar -->
                        <span
                            :style="{
                            backgroundColor: (() => {
                                const arr = addedPolygonLayersStyles[polygonLayerSpecification.name]
                                            .graduatedStyle['fill-color'];
                                const colors = arr.filter((item, j) => !Array.isArray(item) && j > 1);
                                return colors[idx];
                            })(),
                            width: '100%',
                            height: '12px',
                            display: 'block'
                            }"
                        ></span>

                        <!-- range label -->
                        <span
                            style="
                            font-size: 10px;
                            line-height: 1.2;
                            margin-top: 3px;
                            text-align: center;
                            white-space: nowrap;
                            "
                        >
                            {{
                            (() => {
                                const gi = addedPolygonLayersStyles[polygonLayerSpecification.name].graduatedIntervals;
                                const from = idx === 0 ? gi.minMax[0] : gi.intervals[idx - 1];
                                const to   = gi.intervals[idx];
                                return `${from}–${to}`;
                            })()
                            }}
                        </span>
                        </div>
                    </div>
                    </template>

                    <!-- Palette picker (same as your example) -->
                    <v-list style="max-height: 300px; overflow-y: auto;" density="compact">
                        <v-list-item
                            style="min-height: 28px; padding: 2px 12px;"
                            v-for="([, item], i) in Object.entries(colorbrewer.default).filter(([key]) => key !== 'schemeGroups')"
                            :key="i"
                        >
                            <div
                            @click="assignColorPalette(
                                item[5],
                                polygonLayerSpecification.name
                            )"
                            style="cursor: pointer; padding: 4px 0;"
                            >
                            <span
                                v-for="(colorItem, j) in item[5]"
                                :key="j"
                                :style="{
                                backgroundColor: colorItem,
                                width: '52px',
                                height: '15px',
                                display: 'inline-block',
                                margin: '0px'
                                }"
                            ></span>
                            </div>
                        </v-list-item>
                    </v-list>
                </v-menu>
            </v-col>
        </v-row>
    </v-container>
    <v-container v-if="(addedPolygonLayersStyles[polygonLayerSpecification.name].selectedPolygonStyle=='Simple' || addedPolygonLayersStyles[polygonLayerSpecification.name].selectedPolygonStyle=='Categorized') && addedPolygonLayersStyles[polygonLayerSpecification.name]['columnNames']">
        <v-divider  class="mt-0"></v-divider>
       
            <v-row no-gutters class="text-body-2 font-weight-bold mb-1" style="text-align: left">
                <v-col cols="12" sm="4" class="">
                    <p class="text-body-2 font-weight-bold mb-1" > {{ $t('cartography.polygon.outline.outline') }}</p>
                </v-col>
                <v-spacer></v-spacer>
                <v-col cols="12"  sm="2" style="text-align: right;">
                
                    <v-icon
                        variant="text"
                        density="compact"
                        style="margin-right:-2px"
                        @click="addPolygonOutlineSection"
                    >
                        {{addedPolygonLayersStyles[polygonLayerSpecification.name].polygonOutlineSection==true? 'mdi-minus': 'mdi-plus'}}
                    </v-icon>
                </v-col>
            </v-row>
            <v-row  no-gutters  style="text-align: left;" class="d-flex justify-center align-center mt-4" v-if="addedPolygonLayersStyles[polygonLayerSpecification.name].polygonOutlineSection==true">
                <v-col cols="12" sm="4" class=" " >
                    <div class="v-label" >{{ $t('cartography.polygon.outline.opacity') }}</div>
                </v-col>
                <v-col cols="12" sm="8" >
            
                    <v-slider
                        min="0"
                        max="1"
                        step="0.05"
                        hide-details
                        tick-size="4"
                        :thumb-size="12"
                        color="#54B8C4"
                        track-color="#000000"
                        thumb-color="black"
                        v-model="addedPolygonLayersStyles[polygonLayerSpecification.name]['outlineStyleParams']['line-opacity']"
                        @update:modelValue="changeOutlineOpacity"
                        thumb-label
                    >
                    </v-slider>

                </v-col>
            </v-row>
            <v-row  no-gutters  style="text-align: left;" class="d-flex justify-center align-center" v-if="addedPolygonLayersStyles[polygonLayerSpecification.name].polygonOutlineSection==true">
                <v-col cols="12" sm="4" class=" " >
                    <div class="v-label" >{{ $t('cartography.polygon.outline.width') }}</div>
                </v-col>
                <v-col cols="12" sm="8" >
            
                    <v-slider
                        min="0"
                        max="10"
                        step="0.05"
                        hide-details
                        tick-size="4"
                        :thumb-size="12"
                        color="#54B8C4"
                        track-color="#000000"
                        thumb-color="black"
                        v-model="addedPolygonLayersStyles[polygonLayerSpecification.name]['outlineStyleParams']['line-width']"
                        @update:modelValue="changeOutlineWidth"
                        thumb-label
                    >
                    </v-slider>

                </v-col>
            </v-row>
            <v-row no-gutters style="text-align: left;" v-if="addedPolygonLayersStyles[polygonLayerSpecification.name].polygonOutlineSection==true">
                <v-col cols="12" sm="2" class=" ">
                    <div class="v-label" >{{ $t('cartography.polygon.outline.color') }}</div>
                </v-col>
                <v-col cols="12" sm="8" class="d-flex justify-center align-center">
                    <v-menu :close-on-content-click="false"  location="start">
                        <template v-slot:activator="{ props }">
                            <div
                                class="color-strip ml-2"
                                v-bind="props"
                                :style="{ backgroundColor: addedPolygonLayersStyles[polygonLayerSpecification.name]['outlineStyleParams']['line-color'], cursor:'pointer' }"
                            ></div>
                        </template>
                        <v-card>
                            <v-card-title>
                                {{ $t('cartography.polygon.outline.color') }}
                            </v-card-title>
                            <v-card-item>
                            
                            <v-color-picker
                                dot-size="13"
                                swatches-max-height="100"
                                v-model="addedPolygonLayersStyles[polygonLayerSpecification.name]['outlineStyleParams']['line-color']"
                                @update:modelValue="changeOutlineColor"
                                :swatches="colorRecommendation"
                                show-swatches
                                elevation="0"
                            ></v-color-picker>
                        </v-card-item>
                        </v-card>
                    </v-menu>
                    <span class="ml-1 mb-1">{{ addedPolygonLayersStyles[polygonLayerSpecification.name]['outlineStyleParams']['line-color'] }}</span>
                
                </v-col>

            </v-row>
            <v-row no-gutters style="text-align: left;" v-if="addedPolygonLayersStyles[polygonLayerSpecification.name].polygonOutlineSection==true">
            
            <v-col cols="12" sm="4" class=" mt-3">
                <div class="v-label" >{{ $t('cartography.polygon.outline.cap') }}</div>
            </v-col>
            <v-col cols="12"  sm="8" >
                <v-select
                    label="Select"
                    density="compact"
                    variant="solo"
                    hide-details
                    :items="lineJoinOptions"
                    v-model="addedPolygonLayersStyles[polygonLayerSpecification.name]['outlineStyleParams']['line-join']"
                    @update:modelValue="changeLineCap"
                    prepend-avatar= 'point.png'
                ></v-select>
                
            </v-col>
        </v-row>
       
            
</v-container>
   
 </v-card>
</template>

<script setup>

import { ref, defineEmits } from "vue"
import { storeToRefs } from 'pinia'
import { usePolygonStyleStore } from '../stores/polygonStyle'
import { useLayerStyleStore } from '../stores/layerStyle'
//import { useCartographyStore } from '../stores/cartography'
import {
    getLayerColumnNames, getDistinctValuesPerColumnNameFromDB, classification
} from "../services/backend.calls";
import * as colorbrewer from 'colorbrewer';
import { useProgressStore } from '@/stores/progress'
import { useAlertStore } from '@/stores/alert'
import { useaddedDatasetsStore } from '../stores/addedDatasets'
const addedDatasetsStore = useaddedDatasetsStore()
const polygonStyleStore = usePolygonStyleStore()

const alertStore = useAlertStore()
const progressStore = useProgressStore()


//let { catographyUIVisibility } = storeToRefs(useCartographyStore())

let { tableNames } = storeToRefs(useLayerStyleStore())

const emit = defineEmits(["setLayerPintProperty", "addLayerToMap", "setLayerLayoutProperty", "removeLayerFromMap", "setLayerZoomrange"]);
let style = ref({})
let layout = ref({})
let layerType = ref('')

let { polygonLayerSpecification, addedPolygonLayersStyles, polygonStyles, colorRecommendation, lineJoinOptions } = storeToRefs(usePolygonStyleStore())
    

const changeFillColor = (value)=>{
    emit(
        "setLayerPintProperty",
        polygonLayerSpecification.value.name,
        'fill-color',
        value
    )
}
const changePolygonFillOpacity = (value)=>{
    emit(
        "setLayerPintProperty",
        polygonLayerSpecification.value.name,
        'fill-opacity',
        value
    )
}
const changeFillOutlineColor = (value)=>{
    emit(
        "setLayerPintProperty",
        polygonLayerSpecification.value.name,
        'fill-outline-color',
        value
    )
}

const addPolygonOutlineSection = ()=>{
    polygonStyleStore.togglePolygonOutlineSection(polygonLayerSpecification.value.name)
    addPolygonOutlineLayer()
}
const addPolygonOutlineLayer = ()=>{
    style.value = {
            'line-width':1,
            'line-color': "#FFFFFF",
            'line-opacity': 1,
        }
        layout.value = {}
        layerType.value = "line"
        let layerSpecifications = {
            layerNameInDatabase: polygonLayerSpecification.value.name,
            id: polygonLayerSpecification.value.name + " line",
            layerType: layerType,
            sourceType: "vector_tile",
            layout: layout,
            style: style
        };
        const sublayers = tableNames.value[tableNames.value.findIndex(obj => obj.name == polygonLayerSpecification.value.name)]['sublayers'];
        const labelExists = sublayers.some(sublayer => sublayer === polygonLayerSpecification.value.name + " line");
        if (labelExists==false) {
            emit("addLayerToMap", layerSpecifications);
            let index = tableNames.value.findIndex(obj => obj.name==polygonLayerSpecification.value.name);
            tableNames.value[index]['sublayers'].push(polygonLayerSpecification.value.name + " line")
        } 
}

const changeOutlineOpacity = (value)=>{
    emit(
        "setLayerPintProperty",
        polygonLayerSpecification.value.name + ' line',
        'line-opacity',
        value
    )
}
const changeOutlineWidth = (value)=>{
    emit(
        "setLayerPintProperty",
        polygonLayerSpecification.value.name + ' line',
        'line-width',
        value
    )
}
const changeOutlineColor = (value)=>{
    emit(
        "setLayerPintProperty",
        polygonLayerSpecification.value.name + ' line',
        'line-color',
        value
    )
}
const changeLineCap = ()=>{
    emit(
        "setLayerLayoutProperty",
        polygonLayerSpecification.value.name + ' line',
        'line-join',
        addedPolygonLayersStyles.value[polygonLayerSpecification.value.name]['outlineStyleParams']['line-join']
    )
}



const addAssociatedLayer = async (item) => {


    const layerName = polygonLayerSpecification.value.name

    const externalLayer =
        addedDatasetsStore.addedExternallayers[layerName]

    if (item === "Categorized" || item === "Graduated") {

        if (!addedPolygonLayersStyles.value[layerName].columnNames) {

            let columnNames

            // ---------------------------------------------
            // Uploaded GeoJSON
            // ---------------------------------------------
            if (externalLayer?.data?.features?.length) {

                const properties = externalLayer.data.features[0].properties

                columnNames = Object.keys(properties)

            }

            // ---------------------------------------------
            // PostGIS
            // ---------------------------------------------
            else {

                columnNames =
                    await getLayerColumnNames(layerName)
            }

            polygonStyleStore.addLayerColumnNames(
                layerName,
                columnNames
            )
        }
        if (item === "Categorized") {
           emit(
            "setLayerPintProperty",
            layerName,
            "fill-color",
            addedPolygonLayersStyles.value[layerName]['categorizedStyle']['fill-color']
        )
        } else if (item === "Graduated") {
            emit(
                "setLayerPintProperty",
                layerName,
                "fill-color",
                addedPolygonLayersStyles.value[layerName]['graduatedStyle']['fill-color']
            )
        }
        
    }

    else if (item === "Simple") {

        emit(
            "setLayerPintProperty",
            layerName,
            "fill-color",
            addedPolygonLayersStyles.value[layerName]['fill-color']
        )

        emit(
            "setLayerPintProperty",
            layerName,
            "fill-opacity",
            addedPolygonLayersStyles.value[layerName]['fill-opacity']
        )

        emit(
            "setLayerPintProperty",
            layerName,
            "fill-outline-color",
            addedPolygonLayersStyles.value[layerName]['fill-outline-color']
        )
    }
}

const categorizeLayer = async () => {

    progressStore.setProgressBar({
        text: "Kategorisierung",
        progress: true
    })

    const layerName = polygonLayerSpecification.value.name

    const selectedColumn =
        addedPolygonLayersStyles.value[layerName]
            .selectedCategoryColumn

    const externalLayer =
        addedDatasetsStore.addedExternallayers[layerName]

    let distinctValues

    // --------------------------------------------------
    // Uploaded GeoJSON
    // --------------------------------------------------

    if (externalLayer?.data?.features?.length) {

        distinctValues = [
            ...new Set(
                externalLayer.data.features
                    .map(feature =>
                        feature.properties?.[selectedColumn]
                    )
                    .filter(value =>
                        value !== null &&
                        value !== undefined &&
                        value !== ''
                    )
            )
        ]
        
        polygonStyleStore.assignCategorizedIntervals(
            layerName,
            distinctValues
        )

    }

    // --------------------------------------------------
    // PostGIS
    // --------------------------------------------------

    else {

        distinctValues =
            await getDistinctValuesPerColumnNameFromDB({
                columnName: selectedColumn,
                tableName: layerName
            })
    }

    // --------------------------------------------------
    // Create categorized style
    // --------------------------------------------------

    if (Array.isArray(distinctValues)) {

        const numCategories = distinctValues.length

        const colorScheme =
            colorbrewer.default.Spectral[numCategories] ||
            colorbrewer.default.Spectral[6]

        const matchExpression = [
            'match',
            ['get', selectedColumn]
        ]

        distinctValues.forEach((value, index) => {

            matchExpression.push(
                value,
                colorScheme[index % colorScheme.length]
            )

        })

        // Default color
        matchExpression.push('white')

        emit(
            "setLayerPintProperty",
            layerName,
            'fill-color',
            matchExpression
        )

        polygonStyleStore.addCategorizedStyle(
            layerName,
            matchExpression
        )

    } else {

        alertStore.setAlert({
            text: distinctValues,
            timeout: 3000
        })
    }

    progressStore.setProgressBar({
        progress: false
    })
}

const changeCategoryColorInstance = ()=>{
    
    emit(
        "setLayerPintProperty",
        polygonLayerSpecification.value.name,
        'fill-color',
        addedPolygonLayersStyles.value[polygonLayerSpecification.value.name]['categorizedStyle']['fill-color']
    )
}

const classifyLayer = async () => {
    const layerName = polygonLayerSpecification.value.name

    const selectedColumn =
        addedPolygonLayersStyles.value[layerName]
            .selectedGraduatedColumn

    const features =
        addedDatasetsStore.addedExternallayers[layerName]
            ?.data?.features || []

    const data = features
        .map(feature => feature.properties?.[selectedColumn])
        .filter(value =>
            value !== null &&
            value !== undefined &&
            value !== ''
        )

    if (!data.length) return

    const classificationResult =
        await classification(data, 'NaturalBreaks')

    const colorScheme =
        colorbrewer.default.RdPu[5]
        

    const intervals =
        classificationResult.intervals_5_classes

    polygonStyleStore.assignGraduatedIntervals(
        layerName,
        intervals
    )

    const expression = [
        'case',

        // Class 1
        [
            '<=',
            ['get', selectedColumn],
            intervals.intervals[0]
        ],
        colorScheme[0],

        // Class 2
        [
            '<=',
            ['get', selectedColumn],
            intervals.intervals[1]
        ],
        colorScheme[1],

        // Class 3
        [
            '<=',
            ['get', selectedColumn],
            intervals.intervals[2]
        ],
        colorScheme[2],

        // Class 4
        [
            '<=',
            ['get', selectedColumn],
            intervals.intervals[3]
        ],
        colorScheme[3],

        // Class 5
        colorScheme[4]
    ]


    emit(
        'setLayerPintProperty',
        layerName,
        'fill-color',
        expression
    )
    polygonStyleStore.addGraduatedStyle(
            layerName,
            expression
        )

}

const assignColorPalette = (palette, layerName) => {

  const style = addedPolygonLayersStyles.value[layerName].graduatedStyle['fill-color'];

  let colorIdx = 0;
  for (let i = 0; i < style.length; i++) {
    if (!Array.isArray(style[i]) && typeof style[i] === 'string' && i > 1) {
      style[i] = palette[colorIdx++];
    }
  }

  addedPolygonLayersStyles.value[layerName].graduatedStyle['fill-color'] = [...style];
  emit(
        'setLayerPintProperty',
        layerName,
        'fill-color',
        style
    )
}
</script>

<style scoped>
.polygon-style-ui{
    overflow-y: scroll;
    background: transparent;        
}
.color-strip {
  width: 18px; 
  height: 18px; 
  display: inline-block; 
  transition: border 0.2s ease;
  border-radius: 4px;
}
.text-overflow-ellipsis {
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
  max-width: 120px;
}
</style>