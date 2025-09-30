echo -n "a cow" | python3 -m app.main -E 'a (cat|dog)'; rc=$?; echo "exit code: $rc";
echo -n "caats" | ./your_program.sh -E "ca+ts"