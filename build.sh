#!/bin/bash
#
# Build the ebook from LaTeX sources.
# Creates PDF, EPUB and MOBI files in the `_dist/` directory.
# The temporary `_build/` directory can be removed afterwards.

set -e -o pipefail

REPO_ROOT="$(realpath -e $(dirname $0))"

echo "-- Build started in ${REPO_ROOT}"

SRC_DIR="${REPO_ROOT}/src"
BUILD_DIR="${REPO_ROOT}/_build"
DIST_DIR="${REPO_ROOT}/_dist"

if [[ ! -f "${SRC_DIR}/images/cover-image.xbb" ]]; then
    echo
    echo "-- Extracting XBB ..."
    extractbb -x "${SRC_DIR}/images/cover-image.jpg"
fi

# Copy the entire source tree, this makes dealing with latex/tex4ebook easier
mkdir -p "${BUILD_DIR}"
cp -a "${SRC_DIR}"/* "${BUILD_DIR}"

### LATEX -> PDF

echo
echo "-- Building PDF ..."
pushd ${BUILD_DIR}
pdflatex -output-format=pdf thebook.tex
pdflatex -output-format=pdf thebook.tex
makeindex thebook.idx
pdflatex -output-format=pdf thebook.tex

ln -vf thebook.pdf "${DIST_DIR}/thebook.pdf"
popd

### LATEX -> EPUB

echo
echo "-- Building EPUB ..."
pushd ${BUILD_DIR}
tex4ebook -m index -c thebook.cfg -e thebook.mk4 -f epub thebook.tex

ln -vf thebook.epub "${DIST_DIR}"/thebook.epub
popd

### EPUB -> MOBI

echo
echo "-- Building MOBI ..."
pushd ${BUILD_DIR}
ebook-convert thebook.epub thebook.mobi

ln -vf thebook.mobi "${DIST_DIR}"/thebook.mobi
popd

echo
echo "** All done!"
