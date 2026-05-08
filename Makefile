.PHONY: all clean scad stl

# Detect OpenSCAD
OPENSCAD_CMD := $(shell command -v openscad 2> /dev/null)
ifndef OPENSCAD_CMD
	ifneq ("$(wildcard /Applications/OpenSCAD.app/Contents/MacOS/OpenSCAD)","")
		OPENSCAD_CMD := /Applications/OpenSCAD.app/Contents/MacOS/OpenSCAD
	endif
endif

SCAD_FILES := $(wildcard scad_models/*.scad)
STL_FILES := $(patsubst scad_models/%.scad,stl_models/%.stl,$(SCAD_FILES))

all: stl

scad:
	python3 generate_catalog.py

stl: scad $(STL_FILES)

stl_models/%.stl: scad_models/%.scad
	@mkdir -p stl_models
	@if [ -z "$(OPENSCAD_CMD)" ]; then \
		echo "Error: OpenSCAD not found. Please install OpenSCAD to generate STLs."; \
		exit 1; \
	fi
	$(OPENSCAD_CMD) -o $@ $<
	@echo "Compiled $@"

clean:
	rm -rf scad_models stl_models
