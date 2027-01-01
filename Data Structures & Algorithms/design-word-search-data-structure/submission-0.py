class TrieNode:
    def __init__(self):
        self.next = [None]*26
        self.end = False


class WordDictionary:

    def __init__(self):
        self.root = TrieNode()

    def addWord(self, word: str) -> None:
        curr = self.root

        for w in word:
            i = ord(w) - ord('a')

            if not curr.next[i]:
                curr.next[i] = TrieNode()

            curr = curr.next[i]

        curr.end = True

    def search(self, word: str) -> bool:

        def dfs(node, i):
            if i == len(word):
                return node.end

            if word[i] == ".":
                for child in node.next:
                    if child and dfs(child, i+1):
                        return True

                return False

            else:
                a = ord(word[i]) - ord('a')

                if not node.next[a]:
                    return False

                return dfs(node.next[a], i+1)

        return dfs(self.root, 0)