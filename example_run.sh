echo -n "cat" | python3 -m app.main -E 'ca?a?t'; rc=$?; echo "exit code: $rc";
echo -n "caats" | ./your_program.sh -E "ca+ts"