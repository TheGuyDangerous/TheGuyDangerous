from collections import Counter
from datetime import datetime, timedelta, timezone

from common import graphql

IST = timezone(timedelta(hours=5, minutes=30))
PROFILE = """query($login:String!){user(login:$login){id followers{totalCount} merged:pullRequests(states:MERGED){totalCount} issues{totalCount}
repositories(first:100,ownerAffiliations:OWNER,isFork:false,privacy:PUBLIC){totalCount nodes{stargazerCount primaryLanguage{name}}}
contributionsCollection{contributionYears contributionCalendar{totalContributions weeks{contributionDays{date contributionCount contributionLevel}}}
commitContributionsByRepository(maxRepositories:100){contributions{totalCount} repository{nameWithOwner isPrivate primaryLanguage{name}}}}}}"""
YEAR = """query($login:String!,$from:DateTime!,$to:DateTime!){user(login:$login){contributionsCollection(from:$from,to:$to){contributionCalendar{weeks{contributionDays{date contributionCount}}}}}}"""
COMMITS = """query($owner:String!,$name:String!,$id:ID!,$since:GitTimestamp!){repository(owner:$owner,name:$name){defaultBranchRef{target{... on Commit{history(first:100,author:{id:$id},since:$since){nodes{committedDate}}}}}}}"""


def streaks(days):
    today = max(days)
    longest = run = 0
    for day in sorted(days):
        run = run + 1 if days[day] else 0
        longest = max(longest, run)
    current, day = 0, today if days[today] else today - timedelta(days=1)
    while days.get(day):
        current, day = current + 1, day - timedelta(days=1)
    return current, longest


def load(login):
    user = graphql(PROFILE, login=login)["user"]
    year = user["contributionsCollection"]
    now = datetime.now(timezone.utc)
    days = {}
    for y in year["contributionYears"]:
        end = min(now, datetime(y, 12, 31, 23, 59, 59, tzinfo=timezone.utc))
        part = graphql(YEAR, login=login, **{"from": f"{y}-01-01T00:00:00Z", "to": end.strftime("%Y-%m-%dT%H:%M:%SZ")})
        for week in part["user"]["contributionsCollection"]["contributionCalendar"]["weeks"]:
            days.update({datetime.fromisoformat(d["date"]).date(): d["contributionCount"] for d in week["contributionDays"]})
    public = [c for c in year["commitContributionsByRepository"] if not c["repository"]["isPrivate"]]
    by_commits, hours = Counter(), Counter()
    since = (now - timedelta(days=365)).strftime("%Y-%m-%dT%H:%M:%SZ")
    for entry in public:
        repo = entry["repository"]
        if repo["primaryLanguage"]:
            by_commits[repo["primaryLanguage"]["name"]] += entry["contributions"]["totalCount"]
        owner, name = repo["nameWithOwner"].split("/")
        branch = graphql(COMMITS, owner=owner, name=name, id=user["id"], since=since)["repository"]["defaultBranchRef"]
        for commit in branch["target"]["history"]["nodes"] if branch else []:
            hours[datetime.fromisoformat(commit["committedDate"].replace("Z", "+00:00")).astimezone(IST).hour] += 1
    repos = user["repositories"]
    current, longest = streaks(days)
    return {
        "current": current, "longest": longest, "total": sum(days.values()),
        "recent": [days[d] for d in sorted(days)][-44:],
        "year": year["contributionCalendar"]["totalContributions"],
        "weeks": [w["contributionDays"] for w in year["contributionCalendar"]["weeks"]],
        "stars": sum(r["stargazerCount"] for r in repos["nodes"]), "repos": repos["totalCount"],
        "merged": user["merged"]["totalCount"], "issues": user["issues"]["totalCount"], "followers": user["followers"]["totalCount"],
        "by_repos": Counter(r["primaryLanguage"]["name"] for r in repos["nodes"] if r["primaryLanguage"]),
        "by_commits": by_commits, "hours": hours,
    }
