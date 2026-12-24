#!/bin/sh
set -e # Exit early if any commands fail
exec uv run --quiet pytest -v "$@"
