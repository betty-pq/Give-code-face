  START  
  INPUT Score1   
  INPUT Score2   
  INPUT Score3  
  IF Score1 \< 0 OR Score2 \< 0 OR Score3 \< 0 OR Score1 \> 100 OR Score2 \> 100 OR Score3  \> 100   
  THEN  
 OUTPUT "Invalid score entered. Please crosscheck your scores."  
 STOP  
  ENDIF

  IF Score1 \>= 90 THEN  
    OUTPUT "Intro to Computing grade: A\*(Pass)"  
  ELSE IF Score1 \>= 80 THEN  
    OUTPUT "Intro to Computing grade: A(Pass)"  
  ELSE IF Score1 \>= 70 THEN  
    OUTPUT "Intro to Computing grade: B(Pass)"  
  ELSE IF Score1 \>= 60 THEN  
    OUTPUT "Intro to Computing grade: C(Pass)"  
  ELSE IF Score1 \>= 50 THEN  
    OUTPUT "Intro to Computing grade: D(Fail)"  
  ELSE IF Score1 \>= 40 THEN  
    OUTPUT "Intro to Computing grade: E(Fail)"  
  ELSE  
    OUTPUT "Intro to Computing grade: F(Fail)"  
  ENDIF

  IF Score2 \>= 90 THEN  
    OUTPUT "Calculus grade: A\*(Pass)"  
  ELSE IF Score2 \>= 80 THEN  
    OUTPUT "Calculus grade: A(Pass)"  
  ELSE IF Score2 \>= 70 THEN  
    OUTPUT "Calculus grade: B(Pass)"  
  ELSE IF Score2 \>= 60 THEN  
    OUTPUT "Calculus grade: C(Pass)"  
  ELSE IF Score2 \>= 50 THEN  
    OUTPUT "Calculus grade: D(Fail)"  
  ELSE IF Score2 \>= 40 THEN  
    OUTPUT "Calculus grade: E(Fail)"  
  ELSE  
    OUTPUT "Calculus grade: F(Fail)"  
  ENDIF

  IF Score3 \>= 90 THEN  
    OUTPUT "Written and Oral Communication grade: A\*(Pass)"  
  ELSE IF Score3 \>= 80 THEN  
    OUTPUT "Written and Oral Communication grade: A(Pass)"  
  ELSE IF Score3 \>= 70 THEN  
    OUTPUT "Written and Oral Communication grade: B(Pass)"  
  ELSE IF Score3 \>= 60 THEN  
    OUTPUT "Written and Oral Communication grade: C(Pass)"  
  ELSE IF Score3 \>= 50 THEN  
    OUTPUT "Written and Oral Communication grade: D(Fail)"  
  ELSE IF Score3 \>= 40 THEN  
    OUTPUT "Written and Oral Communication grade: E(Fail)"  
  ELSE  
    OUTPUT "Written and Oral Communication grade: F(Fail)"  
  ENDIF

  Average  (Score1 \+ Score2 \+ Score3) / 3  
  OUTPUT "Your average this semester is", Average

  IF Average \>= 60 THEN  
    OUTPUT "Congratulations\! You met the required passing average this semester and can progress to the next semester\!"  
  ELSE  
    OUTPUT "Unfortunately, your average did not meet up to the requirement. You will have to retake one or more courses over the summer to progress."  
  ENDIF

STOP

