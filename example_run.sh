echo -n "caats" | python3 -m app.main -E "ca+ts"; rc=$?; echo "exit code: $rc";
echo -n "caats" | ./your_program.sh -E "ca+ts"