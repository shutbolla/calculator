import sys
import time
import math


def evaluate(expr, at):
    expr = simplify(readable(expr)).replace("^","**").replace("ln","math.log")
    if debugging:
        print("from evaluate, final expression used:",expr)
    return eval(expr.replace("x",at))
    
def differentiate(expr):
    if not is_readable(expr): #must be of form (A)OPERAND(B)
        run_error(10)
        
    if expr == "x":
        return "1"
    elif expr == "CONST":
        return "0"
    else:
        try:
            if substring(0,1,expr) == "ln":
                func_expr = get_func_expr(2,expr)
                return f"(({differentiate(func_expr)})/({func_expr}))"
        except:
            ;
    if expr[0] == "(":
        temp = gcbi(0,expr)
        if temp == len(expr)-1:
            return differentiate(substring(1,len(expr)-2,expr))
        elif len(expr) - temp > 3 and is_operand(expr[temp+1]):
            operand = expr[temp+1]
            left_expr = get_left_expression(temp+1,expr)
            right_expr = get_right_expression(temp+1,expr)
            if operand == "*":
                return product_rule(left_expr,right_expr)
            elif operand == "/":
                return quotient_rule(left_expr,right_expr)
            elif operand == "+":
                return addition_rule(left_expr,right_expr)
            elif operand == "-":
                return subtraction_rule(left_expr,right_expr)
            elif operand == "^":
                return power_rule(left_expr,right_expr)
            else:
                run_error(13)
        else:
            run_error(12)
    else:
        try:
            float(expr)
            return "0"
        except:
            run_error(11, expr)
        

def product_rule(left_expr, right_expr):
    return f"((({left_expr})*({differentiate(right_expr)}))+(({differentiate(left_expr)})*({right_expr})))"

def quotient_rule(top_expr, bottom_expr):
    return f"(((({bottom_expr})*({differentiate(top_expr)}))-(({differentiate(bottom_expr)})*({top_expr})))/(({bottom_expr})^2))"

def addition_rule(left_expr,right_expr):
    return f"(({differentiate(left_expr)})+({differentiate(right_expr)}))"

def subtraction_rule(left_expr,right_expr):
    return f"(({differentiate(left_expr)})-({differentiate(right_expr)}))"

def power_rule(left_expr,right_expr):
    return f"((({left_expr})^({right_expr}))*(({differentiate(right_expr)})*(ln({left_expr}))+((({differentiate(left_expr)})*({right_expr}))/({left_expr}))))"             

#power rule:   d/dx( f^g )= (f^g)(g' ln(f) + f' * g / f)        

def is_readable(expr):
    if debugging:
        print("from is_readable, ",end="")
    evaluate_syntax(expr)
    for i in range(len(expr)):
        if is_operand(expr[i]):
            try:
                if not (expr[i-1] == ")" and expr[i+1] == "("):
                    return False
            except:
                ;
    return True



#notes:
#for i in {expr} {expr2} loop,   {expr} is only evaluated once,   but in a while {expr} {expr2}   {expr} evaluated every iteration

def readable(expr): #converts to machine readable syntax
    if debugging:
        print("from readable, ",end="")
    evaluate_syntax(expr)
    
    new_expr = expr
    
    bidmas_isnt_done = True
    while bidmas_isnt_done:
        bidmas_isnt_done, new_expr = aroathpoiwalomboes(new_expr)

    cur_left_expression = ""; cur_right_expression = ""
    i = 0
    while i != len(new_expr):
        if debugging:
            print("from readable, index:",i)
        cur_char = new_expr[i]
        if is_operand(cur_char):
            cur_right_expression = get_right_expression(i, new_expr)
            cur_left_expression = get_left_expression(i,new_expr)
            
            if debugging:
                print(f"from readable, cur right expr: {cur_right_expression}\tcur left expr: {cur_left_expression}\tcur new_expr: {new_expr}",end="")
                
            new_expr = insert_before_index(i,"lol",new_expr) #need to insert 3 random char's before replacing
            i+=3
            new_expr = backwards_replace(i-1,"(("+cur_left_expression+")",new_expr)

            new_expr = insert_after_index(i,"lol",new_expr) #need to insert 3 random char's before replacing

            new_expr = forwards_replace(i+1,"("+cur_right_expression+"))",new_expr)
            i+=4+len(cur_right_expression)

            if debugging:
                print(f"\tnew cur new_expr: {new_expr}")
        elif cur_char == "l" and i+1 != len(new_expr) and new_expr[i+1] == "n" and i+2 != len(new_expr) and new_expr[i+2] != "(": #ln(
            run_error(14)
        else:
            i+=1
    return new_expr

def aroathpoiwalomboes(expr):                                             #apply_readability_once_at_the_highest_priority_
    i = giohpowalomboes(expr)                                            #operand_index_with_at_least_one_missing_bracket_on_either_side
    if i == -1:
        return False, expr
    else:
        cur_right_expression = get_right_expression(i, expr)
        cur_left_expression = get_left_expression(i,expr)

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
    i = 0                                                                       #note: not counting function argument brackets, e.g. ln(x)    
    cur_highest_operand_priority = 0
    cur_index_2_return = -1
    while i != len(expr)-1:
        if debugging:
            print("from giohpowalomboes, index:",i)
        if i == 0:
            i+=1
            continue
        char = expr[i]
        try:
            if is_operand(char) and ((expr[i-1] != ")" or not cbipoafa(i-1,expr)) or expr[i+1] != "(") and cur_highest_operand_priority < gop(char):
                cur_highest_operand_priority = gop(char)
                cur_index_2_return = i
        except:
            ;
        i+=1
    return cur_index_2_return

def cbipoafa(closed_bracket_index, expr): #closed_bracket_isnt_part_of_a_function_argument            #NOTE: update this when adding new functions
    try:
        open_brac_index = gcbi(closed_bracket_index,expr)
        if expr[open_brac_index-1] == "n" and expr[open_brac_index-2] == "l":
            return False
        elif False:
            ;
            #ADD OTHER FUNCTIONS HERE LATER ON
        else:
            return True
    except:
        return True
    
        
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
            try:
                if expr[i+1] == ")":
                    run_error(3)
            except:
                run_error(3)
        elif char == ")":
            if open_bracket_counter == 0:
                run_error(3)
            else:
                open_bracket_counter -= 1
        elif char == "/" or char == "^" or char == "*":
            try:
                if expr[i-1] == "(" or expr[i+1] == ")":
                    run_error(4)
            except:
                run_error(1)
        else:
            error = False
            try:
                if char == "l" and expr[i+1] == "n":
                    error = True
                    if expr[i+2] != "(": #if excepetion occurs then error bool will deal with it
                        run_error(14)
            except:
                if error:
                    run_error(14)
                continue      
    if open_bracket_counter != 0:
        run_error(3)
    if debugging:
        print("no problems")
             
            
def get_func_expr(starting_index, expr): #e.g. ln3+2,   then i wanna get 3,     note: starting_index = index of 3 in this case
    if expr[starting_index] == "(":
        return substring(starting_index+1,gcbi(starting_index,expr)-1,expr)
    else:
        run_error(14)
        
        
def get_right_expression(operand_index, func): #every operation has left and right expression,  e.g. 2*3  , 3 is on right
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
        open_br_index, close_br_index = gcebpto(operand_index,func) #encapsulating bracket indices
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

def get_left_expression(operand_index, func):
    i = operand_index-1
    cur_left_expression = ""
    cbipoafa_bool = True
    if func[i] == ")":      
        cbipoafa_bool = cbipoafa(i,func)    #checking for scenarios of:        ln(A)*B       --we--want--2--convert--to-->      (ln(A))*(B)
    
    #else: bracket doesnt even exist so we say closed bracket isnt part of a function argument, hence we leave it as true 
    
    using_brackets = func[i] == ")" and cbipoafa_bool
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
        open_br_index, close_br_index = gcebpto(operand_index,func) #encapsulating bracket indices,   e.g. ( A +  B)
        if extreme_debugging:
            print(f"from get_left_expr, open_br_index: {open_br_index}, close_br_index: {close_br_index}")
        if open_br_index == None and close_br_index == None:
            if not cbipoafa_bool: #the case of ln(A)*B occurs here
                cur_left_expression += substring(gcbi(i, func)-2,i,func)[::-1]
                i -= (gcbi(i, func)+3)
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
            if not cbipoafa_bool: #the case of ln(A)*B occurs here
                cur_left_expression += substring(gcbi(i, func)-2,i,func)[::-1]
                i -= (gcbi(i, func)+3)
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

def substring(lower_index, upper_index, expr):
    return expr[lower_index : upper_index+1]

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
        
def run_error(error_code, extra_info = None):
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
    elif error_code == 10:
        print("error: invalid differentiation argument")
    elif error_code == 11:
        print(f"error: could not differentiate {extra_info}")
    elif error_code == 12:
        print(f"error: this should be impossible considering syntax is evaluated")
        print(f"       but it seems {extra_info} didn't meat syntax requirements")
    elif error_code == 13:
        print("error: you've really done it this time")
    elif error_code == 14:
        print("error: missing brackets after natural logarithm declaration")
    sys.exit()
    
    
def run_program():
    print("enter 1 for evaluation at a position\nenter 2 for generic evaluation\nenter 3 for differentiation at a position\nenter 4 for differentiation for generic evaluation\nenter 5 for more information/help")
    time.sleep(1)
    variable = input()
    if variable == "1":
        print("enter function: ")
        time.sleep(1)
        func = input()
        print("enter position: ")
        time.sleep(0.5)
        pos = input()
        if debugging:
            print("\nDEBUGGING COMMENTS:")
        print("\nVALUE:\n",evaluate(func,pos))
    elif variable == "2":
        print("enter function: ")
        time.sleep(1)
        func = input()
        if debugging:
            print("\nDEBUGGING COMMENTS:")
        print("\nVALUE:\n",simplify(readable(func)))
    elif variable == "3":
        print("enter function: ")
        time.sleep(1)
        func = input()
        print("enter position: ")
        time.sleep(1)
        pos = input()
        if debugging:
            print("\nDEBUGGING COMMENTS:")
        print("\nVALUE:\n",evaluate(simplify(differentiate(simplify(readable(func)))),pos))
    elif variable == "4":
        print("enter function: ")
        time.sleep(1)
        func = input()
        if debugging:
            print("\nDEBUGGING COMMENTS:")
        print("\nVALUE:\n",simplify(differentiate(simplify(readable(func)))))
    elif variable == "5":
        print("KEY INFO:")
        print("")
        print("1. You must use brackets after declaring a function, e.g. VALID: ln(x)       NOT VALID: lnx")
        print("")
        print("")
        print("2. This program does do BIDMAS")
        print("")
        print("EXTRA INFO:")
        print("")
        print("3. To see debug comments, make the variable debugging = True, and for more you can make extreme_debugging = True")
        print("")
        print("4. I use time.sleep(1) after each user input (since jupyter notebook lags, causing input box to be above the enter xyz message)")
    else:
        print("you needed to enter 1 or 2 or 3 or 4...")

def testing_out_functions():
    _=1
    if False:
        print(delete_at(5,"012345"))
        print(forwards_replace(4, "67", "0123456"))
        print(forwards_delete(4, 2, "0123456"))
        print(backwards_replace(3, "678", "012345"))
        print(backwards_replace(5, "678", "012345"))
        print(backwards_delete(4, 2, "012345"))
        print(insert_after_index(2,"ab","012345"))
        print(insert_before_index(2,"ab","012345"))
        evaluate_syntax("(((x))((1))(1))/(-1)((+1))")  
        print(get_right_expression(2,"23*(6725+(21))+2"))
        print(get_right_expression(2,"23*(6725)+(21)+2"))
        print(get_right_expression(2,"23*6725+(21)+2"))
        print(get_right_expression(9,"23*(6725)+21+2"))
        get_cur_expression(7,"(1)/(x)+2")
        print(readable("1/x"))
        print("result: ",gcbi(18,"(((abcd)(1)(((1)))))"),f"\tcorrect answer: {1}")
        print(readable("1/(x+2)+1"))
        print(readable("1/x+1"))
        print(f"simplify() function converts {readable(readable("1/x"))} to {simplify(readable(readable("1/x")))}")
        print(simplify("(((1)+(2))+(2))"))
        print(simplify("(((1)+(2)))+(2)"))
        print(evaluate("(x+1)/x+2", "3"))
        print(evaluate("(x+1)/(x)+2", "3"))
        print(evaluate("(x+1)/(x+2)", "3"))
        print(substring(1,2,"0123"))

extreme_debugging = False
debugging = False
run_program() 
    
testing_out_functions()


#TODO: add differentiation for more functions (sinx, cosx, tanx, e^x)
#TODO: make it work for phrases like (-2)+(x) and input like -2+x