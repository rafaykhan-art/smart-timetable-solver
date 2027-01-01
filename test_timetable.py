from timetable import solve,find_conflicts
slots=[{"day":"Mon","start":9,"end":11},{"day":"Mon","start":11,"end":13},{"day":"Tue","start":9,"end":11}]
sol=solve(["OOP","DLD","EDC"],slots); assert sol and len(sol)==3 and not find_conflicts(sol)
assert solve(["A","B"],[{"day":"Mon","start":9,"end":11}]) is None
assert find_conflicts({"X":{"day":"Mon","start":9,"end":11},"Y":{"day":"Mon","start":10,"end":12}})==[("X","Y")]
print("ALL TESTS PASSED",sol)
