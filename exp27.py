class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end = False
        self.frequency = 0


class AutocompleteSystem:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word, freq=1):
        node = self.root
        for char in word:
            if char not in node.children:
                node.children[char] = TrieNode()
            node = node.children[char]

        node.is_end = True
        node.frequency += freq
        print(f"Inserted/Updated '{word}' with frequency {node.frequency}")

    def _dfs(self, node, prefix, results):
        if node.is_end:
            results.append((prefix, node.frequency))

        for char in node.children:
            self._dfs(node.children[char], prefix + char, results)

    def get_suggestions(self, prefix, k):
        node = self.root
        for char in prefix:
            if char not in node.children:
                return []
            node = node.children[char]

        results = []
        self._dfs(node, prefix, results)

        # Sort by frequency (descending), then lexicographically
        results.sort(key=lambda x: (-x[1], x[0]))

        return results[:k]


# =========================
# INTERACTIVE SYSTEM
# =========================

autocomplete = AutocompleteSystem()

while True:
    print("\nChoose operation:")
    print("1. Insert word")
    print("2. Get suggestions")
    print("3. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        word = input("Enter word: ").lower()
        freq = int(input("Enter frequency: "))
        autocomplete.insert(word, freq)

    elif choice == "2":
        prefix = input("Enter prefix: ").lower()
        k = int(input("Enter top-k suggestions: "))
        suggestions = autocomplete.get_suggestions(prefix, k)

        if not suggestions:
            print("No suggestions found.")
        else:
            print("Top Suggestions:")
            for word, freq in suggestions:
                print(f"{word} (frequency: {freq})")

    elif choice == "3":
        print("Exiting Autocomplete System.")
        break

    else:
        print("Invalid choice. Try again.")