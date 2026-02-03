#!/bin/bash
INPUT_DIR_PATH="/home/kumada/projects/similarity_search_api/mydata/other_stl_depths/on/samples/S2362_9000509--D"
OUTPUT_DIR_PATH="/home/kumada/data/depth_image_aligner"
uv run python -m src.align_images \
    --input_dir_path ${INPUT_DIR_PATH} \
    --output_dir_path ${OUTPUT_DIR_PATH} \
