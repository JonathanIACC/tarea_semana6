# Imagen base ligera de Nginx
FROM nginx:alpine

# Eliminar configuración por defecto
RUN rm /etc/nginx/conf.d/default.conf

# Copiar configuración de proxy inverso
COPY nginx.conf /etc/nginx/conf.d/default.conf

# Copiar el index.html del catálogo
COPY index.html /usr/share/nginx/html/index.html

# Puerto estándar de Nginx
EXPOSE 80
