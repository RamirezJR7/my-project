#!/bin/bash
cat web/sets_head.js web/sets_lib.js web/sets_body.js > web/sets.js; sed -i "s#^import \* as P from .*#import { LAND, BD, ICE, DESERT } from './land.js';\n&#" web/sets.js
cat web/toonbase.js web/roman.js > web/toon.js
