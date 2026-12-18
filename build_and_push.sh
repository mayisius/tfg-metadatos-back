#!/bin/bash
# construye la imagen del back y la sube a gitHub packages (ghcr.io)

imagen="ghcr.io/strast-upm/tfg-metadatos-back:latest"

docker build -t "$imagen" .
docker push "$imagen"

# antes: 
# #!/bin/bash

# full_path_to_script="$(realpath "${BASH_SOURCE[0]}")"
# script_parent_folder="$(dirname "$full_path_to_script")"

# image_name="strast-upm/automatic_metadata_generation"
# tag="latest"
# # image_repository="docker.io"
# image_repository="ghcr.io"

# sudo docker build --no-cache -t "$image_name":"$tag" "$script_parent_folder"

# sudo docker tag "$image_name" "$image_repository/$image_name:$tag"
# sudo docker push "$image_repository/$image_name:$tag"
