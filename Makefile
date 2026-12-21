EP ?= ep02_phishing
doctor:   ; python tools/cli.py doctor
check:    ; python tools/cli.py check $(EP)
preview:  ; python tools/cli.py render $(EP) --preview
render:   ; python tools/cli.py render $(EP)
cover:    ; python tools/cli.py cover $(EP)
frame:    ; python tools/cli.py frame $(EP) --t $(T)
sheet:    ; python tools/cli.py sheet $(EP) --times $(TIMES)
