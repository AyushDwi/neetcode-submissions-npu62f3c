from collections import defaultdict
class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        
        rows=len(board)
        cols=len(board[0])        
        #row duplication 
        for i in range(rows):
            hashrow=set()
            for j in range(cols):
                if board[i][j]==".":
                    continue
                elif board[i][j] not in hashrow:
                    hashrow.add(board[i][j])
                elif board[i][j] in hashrow:
                    return False

        for i in range(cols):
            hashcol=set()
            for j in range(rows):
                if board[j][i]==".":
                    continue
                elif board[j][i] not in hashcol:
                    hashcol.add(board[j][i])    
                elif board[j][i] in hashcol:
                    return False       
       
        hashmap=defaultdict(list)
        for row in range(rows):
            for col in range(cols):
                if board[row][col]==".":
                    continue
                elif board[row][col] not in hashmap[(row//3)*3+(col//3)]:
                    hashmap[(row//3)*3+(col//3)].append(board[row][col])
                elif board[row][col] in hashmap[(row//3)*3+(col//3)]:
                    return False    
        return True

