#!/bin/bash
# usage: survive.sh <docpath> <factsfile> <outprefix> [short]
ask="What was this doc about? Answer in a short paragraph or a few bullets."
[ "$4" = short ] && ask="What was this doc about? Give me 3 bullets, one line each."
doc=$(realpath $1); facts=$(realpath $2); pre=$(cd $(dirname $3) && pwd)/$(basename $3)
cd /tmp
claude -p "A colleague sent me this document. I did not read it. $ask

---
$(cat $doc)" --model sonnet --tools "" < /dev/null > $pre.summary.txt 2>/dev/null
claude -p "You grade whether a summary kept the key facts of a document. For each FACT, answer KEPT (the summary states it with the same number, date, owner or condition), BLURRED (present but vaguer or wrong: number dropped, owner or date missing, condition weakened), or DROPPED. Output only lines: <n>. <KEPT|BLURRED|DROPPED> - <why in under 10 words>. Then a last line: SCORE kept=<k> blurred=<b> dropped=<d>.

FACTS:
$(nl -w1 -s'. ' $facts)

SUMMARY:
$(cat $pre.summary.txt)" --model sonnet --tools "" < /dev/null > $pre.grade.txt 2>/dev/null
tail -1 $pre.grade.txt
