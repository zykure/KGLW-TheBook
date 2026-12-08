#!/bin/bash

for f in $@; do
    echo "Converting $f to smaller size ..."
    convert $f \
        -resize 500x500 \
        -sampling-factor 4:2:2 \
        -quality 75 \
        ../$f
done
