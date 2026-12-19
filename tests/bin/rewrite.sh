#!/bin/bash
# usage: rewrite.sh <skilldir-root> <label> <doc>   (doc in inputs/, no ext)
root=$1; label=$2; doc=$3
case $doc in
 status) readers="Pak Hendra, the client sponsor at Northwind Bank (busy, decides), and the client project team. It goes by email.";;
 proposal) readers="Mei Lin, operations director at Lumen Logistics (decides and holds budget), and Lumen's CTO, who checks the technical approach.";;
 design) readers="The engineering manager who approves the design, the tech lead, and the bank security team.";;
esac
out=${WD_EVAL:-/tmp/wd-eval}/out/$label; mkdir -p $out
cd "${WD_EVAL:-/tmp/wd-eval}"
claude -p "Read the skill file $root/skills/write-document/SKILL.md and follow it exactly (read its references and run its scripts from $root/skills/write-document/ when it says so). Task: rewrite the document ${WD_EVAL:-/tmp/wd-eval}/inputs/$doc.md. Readers: $readers Do not ask me questions; choose and say what you chose. Do not use any other writing skill. Write the final document as Markdown to $out/$doc.md and put your reply to the user in $out/$doc.reply.md." --model sonnet --permission-mode bypassPermissions --add-dir ${WD_EVAL:-/tmp/wd-eval} < /dev/null > $out/$doc.log 2>&1
