# Problem 2.4 - Social Network Follow Suggestions (Intermediate)
#
# What we have to do:
#     A social app suggests new people to follow by looking at who the
#     people you already follow are following.
#
#     Using a dict of sets (person -> set of people they follow):
#         - suggest accounts the user does NOT follow yet
#         - never suggest the user themselves
#         - rank suggestions by how many of the user's followees follow them
#           (highest first, and by name when counts are equal)
#
#     Sample Input : follows = {
#                        "asha":  {"ravi", "meena", "kiran"},
#                        "ravi":  {"meena", "john"},
#                        "meena": {"john", "kiran", "priya"},
#                        "kiran": {"asha"},
#                    }
#                    user = "asha"
#     Sample Output: [('john', 2), ('priya', 1)]
#
# Hint:
#     - Get the set of people the user already follows.
#     - For each of those people, look at their own set of follows.
#     - Set difference (a - b) removes people the user already follows.
#     - discard(user) removes the user from a set (no error if missing).
#     - Count each suggestion in a dict, then turn it into a list of
#       (name, count) tuples and sort it.


def ranking_key(item: tuple[str, int]) -> tuple[int, str]:
    # Sort by count from high to low (minus sign), then by name A to Z
    name = item[0]
    count = item[1]
    return (-count, name)


def suggest_follows(follows: dict[str, set[str]], user: str) -> list[tuple[str, int]]:
    # People the user already follows (empty set if the user is unknown)
    already_following = follows.get(user, set())

    # How many of the user's followees follow each suggested person
    counts: dict[str, int] = {}

    for followee in already_following:
        # People this followee follows
        their_follows = follows.get(followee, set())

        # Set difference: keep only people the user does not follow yet
        new_people = their_follows - already_following

        # Never suggest the user to themselves
        new_people.discard(user)

        # Add one point for every new person found
        for person in new_people:
            counts[person] = counts.get(person, 0) + 1

    # Turn the dict into a list of (name, count) tuples and rank it
    suggestions = list(counts.items())
    suggestions.sort(key=ranking_key)
    return suggestions


# Sample run from the problem statement
follows = {
    "asha": {"ravi", "meena", "kiran"},
    "ravi": {"meena", "john"},
    "meena": {"john", "kiran", "priya"},
    "kiran": {"asha"},
}
user = "asha"

print(suggest_follows(follows, user))
