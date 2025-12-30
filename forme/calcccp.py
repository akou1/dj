def cal(get_cle):

   ccp = get_cle * 100
   n1 = ccp % 97
   n2 = 85
   cle = 0
   if (n1 + 85) > 97:  
      n2 = (n1 + 85) - 97
   else:  
        n2 = n1 + 85
   if n2 == 97:  
       cle = n2
   else:  
       cle = 97 - n2 
   return cle        
       