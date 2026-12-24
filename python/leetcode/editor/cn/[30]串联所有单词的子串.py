# 给定一个字符串 s 和一个字符串数组 words。 words 中所有字符串 长度相同。 
# 
#  s 中的 串联子串 是指一个包含 words 中所有字符串以任意顺序排列连接起来的子串。 
# 
#  
#  例如，如果 words = ["ab","cd","ef"]， 那么 "abcdef"， "abefcd"，"cdabef"， "cdefab"，
# "efabcd"， 和 "efcdab" 都是串联子串。 "acdbef" 不是串联子串，因为他不是任何 words 排列的连接。 
#  
# 
#  返回所有串联子串在 s 中的开始索引。你可以以 任意顺序 返回答案。 
# 
#  
# 
#  示例 1： 
# 
#  
# 输入：s = "barfoothefoobarman", words = ["foo","bar"]
# 输出：[0,9]
# 解释：因为 words.length == 2 同时 words[i].length == 3，连接的子字符串的长度必须为 6。
# 子串 "barfoo" 开始位置是 0。它是 words 中以 ["bar","foo"] 顺序排列的连接。
# 子串 "foobar" 开始位置是 9。它是 words 中以 ["foo","bar"] 顺序排列的连接。
# 输出顺序无关紧要。返回 [9,0] 也是可以的。
#  
# 
#  示例 2： 
# 
#  
# 输入：s = "wordgoodgoodgoodbestword", words = ["word","good","best","word"]
# 输出：[]
# 解释：因为 words.length == 4 并且 words[i].length == 4，所以串联子串的长度必须为 16。
# s 中没有子串长度为 16 并且等于 words 的任何顺序排列的连接。
# 所以我们返回一个空数组。
#  
# 
#  示例 3： 
# 
#  
# 输入：s = "barfoofoobarthefoobarman", words = ["bar","foo","the"]
# 输出：[6,9,12]
# 解释：因为 words.length == 3 并且 words[i].length == 3，所以串联子串的长度必须为 9。
# 子串 "foobarthe" 开始位置是 6。它是 words 中以 ["foo","bar","the"] 顺序排列的连接。
# 子串 "barthefoo" 开始位置是 9。它是 words 中以 ["bar","the","foo"] 顺序排列的连接。
# 子串 "thefoobar" 开始位置是 12。它是 words 中以 ["the","foo","bar"] 顺序排列的连接。 
# 
#  
# 
#  提示： 
# 
#  
#  1 <= s.length <= 10⁴ 
#  1 <= words.length <= 5000 
#  1 <= words[i].length <= 30 
#  words[i] 和 s 由小写英文字母组成 
#  
# 
#  Related Topics 哈希表 字符串 滑动窗口 👍 1350 👎 0


from typing import List


# leetcode submit region begin(Prohibit modification and deletion)
class Solution:
    def findSubstring(self, s: str, words: List[str]) -> List[int]:
        from collections import Counter, defaultdict

        if not words or not words[0]:
            return []

        width, count = len(words[0]), len(words)
        if len(s) < width * count:
            return []

        target = Counter(words)
        ans = []
        # 枚举单词起点的余数，每次以一个单词为单位滑动窗口。
        for offset in range(width):
            left = offset
            used = 0
            window = defaultdict(int)
            for right in range(offset, len(s) - width + 1, width):
                word = s[right:right + width]
                if word not in target:
                    window.clear()
                    used = 0
                    left = right + width
                    continue

                window[word] += 1
                used += 1
                # 当前单词出现过多时，从左侧移除单词直到恢复合法频次。
                while window[word] > target[word]:
                    removed = s[left:left + width]
                    window[removed] -= 1
                    used -= 1
                    left += width

                # 所有单词的频次均不超过目标，总数相等时必然完全匹配。
                if used == count:
                    ans.append(left)

        return ans
# leetcode submit region end(Prohibit modification and deletion)
