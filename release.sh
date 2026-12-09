#!/bin/bash
#
# Create a GitHub release with the ebook output files.
# Release name is the current date in `YYYY-MM-DD` format.

REL_NAME=$(date +'%Y.%m.%d')
REL_TITLE="${REL_NAME}"
REL_FILES="dist/thebook.pdf dist/thebook.epub dist/thebook.mobi"

gh release create "${REL_NAME}" -t "${REL_TITLE}" -n "" ${REL_FILES}
