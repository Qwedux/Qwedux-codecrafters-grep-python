echo -n "I see 42 dogs" | python3 -m app.main -E '^I see \d+ (cat|dog)s?$'; rc=$?; echo "exit code: $rc";
echo -n "caats" | ./your_program.sh -E "ca+ts"