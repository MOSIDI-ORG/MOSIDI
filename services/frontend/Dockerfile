FROM node:22-alpine AS build-stage

WORKDIR /app

ENV PATH /app/node_modules/.bin:$PATH


COPY package.json .
COPY package-lock.json .
RUN npm ci
COPY . .

RUN npm run build

# production stage: create NGINX server
FROM nginx:stable-alpine as production-stage

COPY --from=build-stage ./app/dist /usr/share/nginx/html/app/

EXPOSE 80 443
CMD ["nginx", "-g", "daemon off;"]