#!/bin/bash
# usage: rewrite.sh <skilldir-root> <label> <doc>   (doc in $WD_EVAL/inputs/, no ext)
# Two turns, like a real user: turn 1 asks for the document and gets the outline;
# turn 2 confirms the outline ("Yes, that is good. Write it.") and gets the draft.
root=$1; label=$2; doc=$3
case $doc in
 status) readers="Pak Hendra, the client sponsor at Northwind Bank (busy, decides), and the client project team. It goes by email.";;
 proposal) readers="Mei Lin, operations director at Lumen Logistics (decides and holds budget), and Lumen's CTO, who checks the technical approach.";;
 design) readers="The engineering manager who approves the design, the tech lead, and the bank security team.";;
 sysdesign) readers="The bank's Architecture Review Board (approves the target architecture), Pak Yusuf's security team, and the delivery tech lead who builds it. Write it as the system design document for the ARB.";;
esac
W=${WD_EVAL:-/tmp/wd-eval}; out=$W/out/$label; mkdir -p $out; cd "$W"
sid=$(uuidgen | tr A-Z a-z)
claude -p "Read the skill file $root/skills/write-document/SKILL.md and follow it exactly (read its references and run its scripts from $root/skills/write-document/ when it says so). Task: write the document from the source $W/inputs/$doc.md. Readers: $readers If the skill tells you to ask me something, ask in your reply and stop; I will answer. Do not use any other writing skill. When you write the final document, write it as Markdown to $out/$doc.md." \
  --session-id $sid --model sonnet --permission-mode bypassPermissions --add-dir "$W" < /dev/null > $out/$doc.turn1.md 2>&1
if [ ! -f $out/$doc.md ]; then
  claude -p "Yes, that is good. Write it. Answer any other question yourself, say what you chose, and write the final document to $out/$doc.md." \
    --resume $sid --model sonnet --permission-mode bypassPermissions --add-dir "$W" < /dev/null > $out/$doc.turn2.md 2>&1
fi
