Fundera pa om `shutil.move` kan behova toleransvag nar namn redan finns i AVVISAD_DIR (idag kraschar flytten om fil finns dar). Inte foremal for 757; separat spec vid behov.
scripts/server.sh kan sanera eventuell befintlig `logs/server.pid*` vid start sa den aldrig blir kvar efter krasch; separat spec.
