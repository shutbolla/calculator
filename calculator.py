print("started running")
import sys
import time
    

#print("enter function to differentiate")
#func = input()


# def differentiate(func):
#     if func == "ln(x)":
#         return "1/x"
#     elif func == "x":
#         return "1"
#     elif func == "sin(x)":
#         return "cos(x)"

# def differentiate(func, at):
#     print("")

def evaluate(expr, at):
    if debugging:
        print("\nDEBUGGING COMMENTS:")
    expr = simplify(readable(expr)).replace("^","**")
    if debugging:
        print("from evaluate, final expression used:",expr)
    return eval(expr.replace("x",at))
    
    
    
#notes:
#for i in {expr} {expr2} loop,   {expr} is only evaluated once,   but in a while {expr} {expr2}   {expr} evaluated every iteration
#
#interesting syntax: func.replace("x",y)

# class function:
#     NATURAL_LOG = "ln"
#     SIN = "sin"
#     COS = "cos"
#     EXP = "e"

def readable(func): #converts to machine readable syntax
    if debugging:
        print("from readable, ",end="")
    evaluate_syntax(func)
    
    readable_func = func
    
    bidmas_isnt_done = True
    while bidmas_isnt_done:
        bidmas_isnt_done, readable_func = aroathpoiwalomboes(readable_func)

    cur_left_expression = ""; cur_right_expression = ""
    i = 0
    while i != len(readable_func):
        if debugging:
            print("from readable, index:",i)
        cur_char = readable_func[i]
        if is_operand(cur_char):
            cur_right_expression = get_cur_right_expression(i, readable_func)
            cur_left_expression = get_cur_left_expression(i,readable_func)
            
            if debugging:
                print(f"from readable, cur right expr: {cur_right_expression}\tcur left expr: {cur_left_expression}\tcur readable_func: {readable_func}",end="")
                
            readable_func = insert_before_index(i,"lol",readable_func) #need to insert 3 random char's before replacing
            i+=3
            readable_func = backwards_replace(i-1,"(("+cur_left_expression+")",readable_func)

            readable_func = insert_after_index(i,"lol",readable_func) #need to insert 3 random char's before replacing

            readable_func = forwards_replace(i+1,"("+cur_right_expression+"))",readable_func)
            i+=4+len(cur_right_expression)

            if debugging:
                print(f"\tnew cur readable_func: {readable_func}")
        else:
            cur_left_expression += cur_char
            i += 1
    return readable_func

def aroathpoiwalomboes(expr):                                             #apply_readability_once_at_the_highest_priority_
    i = giohpowalomboes(expr)                                            #operand_index_with_at_least_one_missing_bracket_on_either_side
    if i == -1:
        return False, expr
    else:
        cur_right_expression = get_cur_right_expression(i, expr)
        cur_left_expression = get_cur_left_expression(i,expr)

        if debugging:
            print(f"from aroathpoiwalomboes, cur right expr: {cur_right_expression}\tcur left expr: {cur_left_expression}\tcur readable_func: {expr}",end="")

        expr = insert_before_index(i,"lol",expr)
        i+=3
        expr = backwards_replace(i-1,"(("+cur_left_expression+")",expr)

        expr = insert_after_index(i,"lol",expr)

        expr = forwards_replace(i+1,"("+cur_right_expression+"))",expr)

        if debugging:
            print(f"\tnew cur readable_func: {expr}")
            
        return True, expr

        
def giohpowalomboes(expr): #get_index_of_highest_priority_operand_with_at_least_one_missing_brackets_on_either_side
    i = 0
    cur_highest_operand_priority = 0
    cur_index_2_return = -1
    while i != len(expr)-1:
        if debugging:
            print("from giohpowalomboes, index:",i)
        if i == 0:
            i+=1
            continue
        char = expr[i]
        if is_operand(char) and (expr[i-1] != ")" or expr[i+1] != "(") and cur_highest_operand_priority < gop(char):
            cur_highest_operand_priority = gop(char)
            cur_index_2_return = i
        i+=1
    return cur_index_2_return
        
def gop(operand): #get_operand_priority
    if operand == "+" or operand == "-":
        return 1
    elif operand == "/" or operand == "*":
        return 2
    elif operand == "^":
        return 3
    else:
        run_error(9)
        
        
def evaluate_syntax(expr):
    if debugging:
        print(f"evaluating syntax {expr}",end="\t")
    open_bracket_counter = 0
    if type(expr) != str:
        run_error(2)
    for i in range(len(expr)):
        char = expr[i]
        if char == "(":
            open_bracket_counter += 1
            if expr[i+1] == ")":
                run_error(3)
        elif char == ")":
            if open_bracket_counter == 0:
                run_error(3)
            else:
                open_bracket_counter -= 1
        elif char == "/" or char == "^" or char == "*":
            if expr[i-1] == "(" or expr[i+1] == ")":
                run_error(4)
    if open_bracket_counter != 0:
        run_error(3)
    if debugging:
        print("no problems")
        
def get_cur_right_expression(operand_index, func): #every operation has left and right expression,  e.g. 2*3  , 3 is on right
    i = operand_index+1
    cur_right_expression = ""
    using_brackets = func[i] == "("
    if using_brackets:
        open_bracket_counter = 1
        cur_right_expression += "("
        i += 1
        while i != len(func):
            char = func[i]
            cur_right_expression += char
            if char == "(":
                open_bracket_counter += 1
            elif char == ")":
                open_bracket_counter -= 1
            if open_bracket_counter == 0:
                if debugging:
                        print("from get_right_expr, ",end="")
                evaluate_syntax(cur_right_expression)
                return cur_right_expression
            i+=1
    else:
        open_br_index, close_br_index = gcebpto(operand_index,func)
        if extreme_debugging:
            print(f"from get_right_expr, open_br_index: {open_br_index}, close_br_index: {close_br_index}")
        if open_br_index == None and close_br_index == None: #btw either should be both None or both not None, else implies error
            while i != len(func):
                char = func[i]
                if is_operand(char):
                    if debugging:
                        print("from get_right_expr, ",end="")
                    evaluate_syntax(cur_right_expression)
                    return cur_right_expression
                cur_right_expression += char
                i+=1
        else:#if open_br_index != None and close_br_index != None:
            while i != len(func):
                if i == close_br_index:
                    if debugging:
                        print("from get_right_expr, ",end="")
                    evaluate_syntax(cur_right_expression)
                    return cur_right_expression
                char = func[i]
                if is_operand(char):
                    if debugging:
                        print("from get_right_expr, ",end="")
                    evaluate_syntax(cur_right_expression)
                    return cur_right_expression
                cur_right_expression += char
                i+=1
    if debugging:
        print("from get_right_expr, ",end="")
    evaluate_syntax(cur_right_expression)
    return cur_right_expression

def get_cur_left_expression(operand_index, func):
    i = operand_index-1
    cur_left_expression = ""
    using_brackets = func[i] == ")"
    if using_brackets:
        closed_bracket_counter = 1
        cur_left_expression += ")"
        i -= 1
        while i != -1:
            char = func[i]
            cur_left_expression += char
            if char == ")":
                closed_bracket_counter += 1
            elif char == "(":
                closed_bracket_counter -= 1
            if closed_bracket_counter == 0:
                cur_left_expression = cur_left_expression[::-1]
                if debugging:
                        print("from get_left_expr, ",end="")
                evaluate_syntax(cur_left_expression)
                return cur_left_expression
            i-=1
    else:
        open_br_index, close_br_index = gcebpto(operand_index,func)
        if extreme_debugging:
            print(f"from get_left_expr, open_br_index: {open_br_index}, close_br_index: {close_br_index}")
        if open_br_index == None and close_br_index == None:
            while i != -1:
                char = func[i]
                if is_operand(char):
                    cur_left_expression = cur_left_expression[::-1] 
                    if debugging:
                        print("from get_left_expr, ",end="")
                    evaluate_syntax(cur_left_expression)
                    return cur_left_expression
                cur_left_expression += char
                i-=1
        else:#if open_br_index != None and close_br_index != None:
            while i != -1:
                if i == open_br_index:
                    cur_left_expression = cur_left_expression[::-1]
                    if debugging:
                        print("from get_left_expr, ",end="")
                    evaluate_syntax(cur_left_expression)
                    return cur_left_expression
                char = func[i]
                if is_operand(char):
                    cur_left_expression = cur_left_expression[::-1] 
                    if debugging:
                        print("from get_left_expr, ",end="")
                    evaluate_syntax(cur_left_expression)
                    return cur_left_expression
                cur_left_expression += char
                i-=1
    cur_left_expression = cur_left_expression[::-1]
    if debugging:
        print("from get_left_expr, ",end="")
    evaluate_syntax(cur_left_expression)
    return cur_left_expression
    

def gcebpto(operand_index, expr): #get_closest_encompassing_bracket_pair_to_operand         encompassing meaning ( A + B )
    i = operand_index
    open_br_index, close_br_index  = None, None
    found = False
    open_br_counter = 0
    while i != len(expr):
        char = expr[i]
        if char == "(":
            open_br_counter += 1
        elif char == ")":  
            if open_br_counter == 0:
                close_br_index = i
                found = True
                break
            else:
                open_br_counter -= 1
        i += 1
    if found:
        open_br_index = gcbi(close_br_index,expr)
    return open_br_index, close_br_index
    
def simplify(expr):
    if debugging:
        print("from simplifying, ",end="")
    evaluate_syntax(expr)
    for i in range(len(expr)-1): 
        if extreme_debugging:
            print(f"from simplifying, index: {i}, expr: {expr}")
        if expr[i] == "(" and expr[i+1] == "(":
            if nooesob(i,gcbi(i,expr),expr): #if of the form ((A)) turn to (A)
                expr = delete_at(gcbi(i,expr),expr)
                expr = delete_at(i,expr)
                return simplify(expr)
            elif gcbi(i+1,expr) == gcbi(i, expr)-1:  #if of the form A+((B))   turn to A+(B)
                expr = delete_at(gcbi(i,expr),expr)
                expr = delete_at(i,expr)
                return simplify(expr)
    return expr


def noib(open_bracket_index, close_bracket_index, expr): #no_operand_inbetween_brackets
    i = open_bracket_index + 1
    while i != close_bracket_index:
        if is_operand(expr[i]):
            return False
        i+=1
    return True

def nooesob(open_bracket_index, close_bracket_index, expr): #no_operand_on_either_side_of_brackets
    is_operand_left, is_operand_right = False, False
    if open_bracket_index != 0:
        is_operand_left = is_operand(expr[open_bracket_index-1])
    if close_bracket_index != len(expr)-1:
        is_operand_right = is_operand(expr[close_bracket_index+1])
    return (not is_operand_left and not is_operand_right)


def is_operand(char):
    return char == "/" or char == "*" or char == "-" or char == "+" or char == "^"

    
def forwards_replace(starting_index, replacer, expr):  #2berepl = "01234567"   replacer = "012"  si = 4
    if starting_index+len(replacer)>len(expr) or len(expr) <= starting_index or starting_index < 0:
        run_error(5)
    return expr[:starting_index] + replacer + expr[len(replacer)+starting_index:]


def backwards_replace(starting_index, replacer, expr):
    if len(replacer) > len(expr) or starting_index+1 < len(replacer) or len(expr) <= starting_index or starting_index < 0:
        run_error(5)
    return expr[:starting_index-len(replacer)+1] + replacer + expr[starting_index+1:]
    
def insert_after_index(index, to_insert,og_string):
    return og_string[:index+1] + to_insert + og_string[index+1:]
    
def insert_before_index(index, to_insert,og_string):
    return og_string[:index] + to_insert + og_string[index:]

def backwards_delete(starting_index, delete_length, expr): #1  #2 #"0123456"
    if delete_length > len(expr) or starting_index+1 < delete_length or len(expr) <= starting_index or starting_index < 0 or len(expr) < delete_length < 1:
        run_error(7)
    return expr[:starting_index-delete_length+1] + expr[starting_index+1:]

def forwards_delete(starting_index, delete_length, expr):
    if starting_index+delete_length > len(expr) or len(expr) < delete_length or delete_length < 1 or len(expr) <= starting_index or starting_index < 0:
        run_error(7)
    return expr[:starting_index] + expr[delete_length+starting_index:]

def delete_at(index, expr):
    if index < 0 or index >= len(expr):
        run_error(8)
    return expr[:index]+expr[index+1:]   

def gcbi(bracket_index, expr): #get_corresponding_bracket_index
    if extreme_debugging:
        print(f"from gcbi, index: {bracket_index},\t",end="")
        evaluate_syntax(expr)
        
    i = bracket_index
    if i >= len(expr) or i < 0:
        run_error(6)
    elif expr[i] == "(":
        open_brac_counter = 0
        while i != len(expr):
            if expr[i] == "(":
                open_brac_counter += 1
            elif expr[i] == ")":
                open_brac_counter -= 1
            if open_brac_counter == 0:
                return i
            i += 1
    elif expr[i] == ")":
        closed_brac_counter = 0
        while i != -1:
            if expr[i] == ")":
                closed_brac_counter += 1
            elif expr[i] == "(":
                closed_brac_counter -= 1
            if closed_brac_counter == 0:
                return i
            i -= 1
    else:
        run_error(6)
        
def run_error(error_code):
    if error_code == 1:
        print("error: invalid operand syntax")
    elif error_code == 2:
        print("error: string type required")
    elif error_code == 3:
        print("error: invalid bracket syntax")
    elif error_code == 4:
        print("error: invalid operand and bracket syntax")
    elif error_code == 5:
        print("error: invalid forward/backward_replace arguments")
    elif error_code == 6:
        print("error: invalid gcbi arguments")
    elif error_code == 7:
        print("error: invalid forward/backward_delete arguments")
    elif error_code == 8:
        print("error: invalid delete_at arguments")
    elif error_code == 9:
        print("error: invalid gop arguments")
    sys.exit()
    
    
def run_program():
    print("enter function: ")
    time.sleep(1)
    func = input()
    print("enter position: ")
    time.sleep(1)
    pos = input()
    print("\nVALUE:\n",evaluate(func,pos))

def testing_out_functions():
    _=1
    #print(delete_at(5,"012345"))
    #print(forwards_replace(4, "67", "0123456"))
    #print(forwards_delete(4, 2, "0123456"))
    #print(backwards_replace(3, "678", "012345"))
    #print(backwards_replace(5, "678", "012345"))
    #print(backwards_delete(4, 2, "012345"))
    #print(insert_after_index(2,"ab","012345"))
    #print(insert_before_index(2,"ab","012345"))
    #evaluate_syntax("(((x))((1))(1))/(-1)((+1))")  
    #print(get_cur_right_expression(2,"23*(6725+(21))+2"))
    #print(get_cur_right_expression(2,"23*(6725)+(21)+2"))
    #print(get_cur_right_expression(2,"23*6725+(21)+2"))
    #print(get_cur_right_expression(9,"23*(6725)+21+2"))
    #get_cur_left_expression(7,"(1)/(x)+2")
    #print(readable("1/x")
    #print("result: ",gcbi(18,"(((abcd)(1)(((1)))))"),f"\tcorrect answer: {1}")
    #print(readable("1/(x+2)+1"))
    #print(readable("1/x+1"))
    #print(f"simplify() function converts {readable(readable("1/x"))} to {simplify(readable(readable("1/x")))}")
    #print(simplify("(((1)+(2))+(2))"))
    #print(simplify("(((1)+(2)))+(2)"))
    #print(evaluate("(x+1)/x+2", "3"))
    #print(evaluate("(x+1)/(x)+2", "3"))
    #print(evaluate("(x+1)/(x+2)", "3"))


extreme_debugging = True
debugging = True
run_program() 
    
testing_out_functions()