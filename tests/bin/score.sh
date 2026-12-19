#!/bin/bash
# usage: score.sh <label>   (raw uses inputs/)
k=$1; cd "${WD_EVAL:-/tmp/wd-eval}"
for d in status proposal design; do
  src=out/$k/$d.md; [ $k = raw ] && src=inputs/$d.md
  for m in open short; do for r in 1 2; do
    (bin/survive.sh $src inputs/$d.facts out/$k/$d.$m.r$r $m | sed "s/^/$k $d $m r$r: /") &
  done; done
done; wait
