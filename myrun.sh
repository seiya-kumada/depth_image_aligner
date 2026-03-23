#!/bin/bash
#INPUT_DIR_PATH="/home/kumada/projects/similarity_search_api/mydata/other_stl_depths/on/samples/A220VC-H01"
#OUTPUT_DIR_PATH="/home/kumada/data/depth_image_aligner"
#uv run python -m src.align_images \
#    --input_dir_path ${INPUT_DIR_PATH} \
#    --output_dir_path ${OUTPUT_DIR_PATH} \

FILENAME="Axle_shaft"
INPUT_DIR_PATH="/home/kumada/data/depth_generator/${FILENAME}"
OUTPUT_DIR_PATH="/home/kumada/data/depth_image_aligner/${FILENAME}"
uv run python -m src.align_images_with_longitude_and_latitude \
    --input_dir_path ${INPUT_DIR_PATH} \
    --output_dir_path ${OUTPUT_DIR_PATH} \
    --longitude_size 4 \
    --latitude_size 6
