"""Timetable solver: backtracking placement avoiding conflicts."""
def overlaps(a,b): return a["day"]==b["day"] and a["start"]<b["end"] and b["start"]<a["end"]
def solve(events,slots):
    """events: names; slots: list of {day,start,end}. Returns {event:slot} or None."""
    placed={}
    def bt(i):
        if i==len(events): return True
        for s in slots:
            if any(overlaps(s,p) for p in placed.values()): continue
            placed[events[i]]=s
            if bt(i+1): return True
            del placed[events[i]]
        return False
    return dict(placed) if bt(0) else None
def find_conflicts(schedule):
    items=list(schedule.items()); out=[]
    for i in range(len(items)):
        for j in range(i+1,len(items)):
            if overlaps(items[i][1],items[j][1]): out.append((items[i][0],items[j][0]))
    return out
if __name__=="__main__":
    slots=[{"day":"Mon","start":9,"end":11},{"day":"Mon","start":11,"end":13},{"day":"Tue","start":9,"end":11}]
    print(solve(["OOP","DLD","EDC"],slots))
