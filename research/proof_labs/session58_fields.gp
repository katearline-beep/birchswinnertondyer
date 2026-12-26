default(realprecision,80);
f=4*x^3-3*x^2-316*x+1156;
divisionpoly=3*x^4-3*x^3-474*x^2+3468*x-7108;
r=polresultant(divisionpoly,y^2-f,x);
print("RESULTANT ",r);
P=subst(r,y,x/9)*9^8/27;
Q=x^4+697815*x^3-2050933608*x^2-350527388701991472;
if(P!=subst(Q,x,x^2),quit(1));
audit(A)={
  my(B,C,v,d);
  if(!polisirreducible(A),error("reducible"));
  B=polredbest(A);
  print("REDUCED ",B);
  C=bnfinit(B,1);
  v=C.cyc;
  d=sum(j=1,#v,v[j]%3==0);
  print("FIELD ",poldegree(B)," signature=",C.sign," disc=",C.disc," cyc=",v," roots=",C.tu[1]," rank3=",d);
  forprime(p=2,5,print("SPLIT ",p," ",apply(z->[z[3],z[4]],idealprimedec(C,p))));
  if(poldegree(B)==8 && (C.sign[1]!=2 || C.sign[2]!=3 || C.cyc!=[3,3] || C.tu[1]!=2 || #idealprimedec(C,3)!=1),error("octic data"));
  print("GRH CONDITIONAL ",poldegree(B));
  return(d)
};
small=audit(Q);
large=audit(P);
print("ANTI CLASS ",large-small);
print("PASS provisional fields only");
quit;
