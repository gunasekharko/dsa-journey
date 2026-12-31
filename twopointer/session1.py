def is_mirror_code(code: str) -> bool:
    """
    Return True if `code` reads the same forward and backward,
    ignoring dashes ('-') and letter case, using O(1) extra space.
    """
    # TODO: write your Type A two-pointer solution here
    left =0
    right=len(code)-1
    while(left<right):
            if(code[left]=='-'):
               left=left+1
            elif(code[right]=='-'):
                right=right-1
            else:
                if(code[left].lower()==code[right].lower()):
                    left=left+1
                    right=right-1
                else:
                    return False
    return True

print(is_mirror_code("AB-1-BA"))

