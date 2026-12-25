#!/bin/bash
# alle vaste beelden naar renders/, drie tegelijk
cd "$(dirname "$0")"; printf '%s\n' "foto1962 150,40 .1 1656x1110" "voorgevel 160,38 0 1700x1050 --vrij" "hoek_rechts 150,38 0 1600x1150 --vrij" "hoek_links 200,38 0 1600x1150 --vrij" "loggia 160,36 .1 1300x1400 --vrij" "toren 165,36 0 1200x1400 --vrij" "vleugel 155,38 .1 1600x1150 --vrij" "ornament 150,40 .1 1500x1100 --vrij" "lucht_voor 150,42 -.1 1600x1200" "lucht_achter 60,45 -.1 1600x1200" "boven 150,45 -.1 1200x1300 --vrij" |
xargs -P 3 -L 1 sh -c './render.sh --camera $0 --zon $1 --licht=$2 --formaat $3 --samples ${SAMPLES:-72} $4 >/dev/null 2>&1 && echo $0'
