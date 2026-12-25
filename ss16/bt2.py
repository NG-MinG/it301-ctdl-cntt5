#https://leetcode.com/problems/decode-the-message/description/
class Solution:
    def decodeMessage(self, key: str, message: str) -> str:
        db = {' ' : ' '}
        ans = ''
        c = 0
        letters = 'abcdefghijklmnopqrstuvwxyz'

        for i in key:
            if i not in db:
                db[i] = letters[c]
                c += 1

        for i in message:
            ans += db[i]
        return ans
