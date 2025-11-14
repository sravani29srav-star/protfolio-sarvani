import java.io.*;
{
class Fibnoci
{
public static void main(String arg[])
{
int a=0;
int b=1;
int n=10;
int next;
System.out.println(a+" "+b);
for(i=2;i<n;i++)
{
next=a+b;
a=b;
b=next;
System.out.println(next);
}
}