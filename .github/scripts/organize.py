import json
import os
import re
import shutil
import urllib.request

# Ordered by priority: specific algorithmic patterns come first,
# so a problem tagged ["Array", "Two Pointers"] goes into Two_Pointers/
TOPIC_PRIORITY = [
    ("Dynamic Programming", "Dynamic_Programming"),
    ("Graph", "Graphs"),
    ("Tree", "Trees"),
    ("Binary Tree", "Trees"),
    ("Binary Search Tree", "Trees"),
    ("Trie", "Tries"),
    ("Backtracking", "Backtracking"),
    ("Sliding Window", "Sliding_Window"),
    ("Two Pointers", "Two_Pointers"),
    ("Binary Search", "Binary_Search"),
    ("Heap (Priority Queue)", "Heap_Priority_Queue"),
    ("Linked List", "Linked_List"),
    ("Stack", "Stack_and_Queue"),
    ("Monotonic Stack", "Stack_and_Queue"),
    ("Queue", "Stack_and_Queue"),
    ("Greedy", "Greedy"),
    ("Divide and Conquer", "Divide_and_Conquer"),
    ("Recursion", "Recursion"),
    ("Hash Table", "Hashing"),
    ("String", "Strings"),
    ("Matrix", "Matrix"),
    ("Prefix Sum", "Arrays"),
    ("Array", "Arrays"),
    ("Bit Manipulation", "Bit_Manipulation"),
    ("Math", "Math"),
]


def clean_readme():
    """Remove the LeetCode Topics block appended by LeetHub."""
    readme_path = "README.md"
    if not os.path.exists(readme_path):
        return

    with open(readme_path, "r", encoding="utf-8") as f:
        content = f.read()

    # Matches <!---LeetCode Topics Start--> ... <!---LeetCode Topics End-->
    cleaned = re.sub(
        r"\n*<!--+-?\s*LeetCode Topics Start\s*-?--+>.*?<!--+-?\s*LeetCode Topics End\s*-?--+>\n*",
        "\n",
        content,
        flags=re.DOTALL,
    )

    if cleaned != content:
        with open(readme_path, "w", encoding="utf-8") as f:
            f.write(cleaned.rstrip() + "\n")
        print("Cleaned LeetHub topic tags from README.md")


def fetch_topic_tags(slug):
    """Fetch official LeetCode topic tags using LeetCode's GraphQL API."""
    url = "https://leetcode.com/graphql"
    payload = json.dumps({
        "query": """
        query questionData($titleSlug: String!) {
          question(titleSlug: $titleSlug) {
            topicTags { name }
          }
        }
        """,
        "variables": {"titleSlug": slug},
    }).encode("utf-8")

    req = urllib.request.Request(
        url,
        data=payload,
        headers={
            "Content-Type": "application/json",
            "User-Agent": "Mozilla/5.0",
        },
    )

    try:
        with urllib.request.urlopen(req, timeout=10) as resp:
            data = json.loads(resp.read().decode("utf-8"))
            tags = data.get("data", {}).get("question", {}).get("topicTags", [])
            return [t["name"] for t in tags]
    except Exception as e:
        print(f"Could not fetch tags for {slug}: {e}")
        return []


def pick_folder(tags):
    """Select the highest-priority folder matching the problem's tags."""
    tag_set = set(tags)
    for leetcode_tag, folder_name in TOPIC_PRIORITY:
        if leetcode_tag in tag_set:
            return folder_name
    return "Miscellaneous"


def organize_folders():
    """Find root-level LeetHub folders (e.g., 1480-running-sum-of-1d-array) and move them."""
    pattern = re.compile(r"^\d+-(.+)$")

    for entry in os.listdir("."):
        if not os.path.isdir(entry):
            continue

        match = pattern.match(entry)
        if not match:
            continue

        slug = match.group(1)
        tags = fetch_topic_tags(slug)
        target_topic = pick_folder(tags)

        os.makedirs(target_topic, exist_ok=True)
        destination = os.path.join(target_topic, entry)

        # If you resubmit an optimized solution, replace the old folder cleanly
        if os.path.exists(destination):
            shutil.rmtree(destination)

        shutil.move(entry, destination)
        print(f"Moved {entry} -> {destination}/ (Tags: {tags})")


if __name__ == "__main__":
    clean_readme()
    organize_folders()
