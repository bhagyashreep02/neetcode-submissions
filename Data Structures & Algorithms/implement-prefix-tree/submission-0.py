class TrieNode:
    def __init__(self):
        self.next = [None]*26
        self.end = False


class PrefixTree:

    def __init__(self):
        self.root = TrieNode()

    def insert(self, word: str) -> None:
        curr = self.root

        for w in word:
            i = ord(w) - ord('a')

            if not curr.next[i]:
                curr.next[i] = TrieNode()

            curr = curr.next[i]

        curr.end = True

    def search(self, word: str) -> bool:
        curr = self.root

        for w in word:
            i = ord(w) - ord('a')

            if not curr.next[i]:
                return False

            curr = curr.next[i]

        return curr.end

    def startsWith(self, prefix: str) -> bool:
        curr = self.root

        for w in prefix:
            i = ord(w) - ord('a')

            if not curr.next[i]:
                return False

            curr = curr.next[i]

        return True