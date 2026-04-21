LATEXMK ?= latexmk
MAIN    ?= main.tex

.PHONY: all clean distclean

all:
	$(LATEXMK) -xelatex $(MAIN)

clean:
	-$(LATEXMK) -c $(MAIN)

distclean:
	-$(LATEXMK) -C $(MAIN)
