FROM harbor.nextgis.net/toolbox-base/ubuntu2204:11

COPY . /opt/avral_hello
RUN pip install --no-cache-dir --editable /opt/avral_hello
