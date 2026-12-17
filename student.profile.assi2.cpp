#include<iostream>
using namespace std;
int main()
{string name;
//string data type can store many character but there can't be space between characters.
int age,fee;
double height;
char is_enrolled;
//char data type can store one character.
cout<<"Enter your name:";
cin>>name;
cout<<"enter your age:";
cin>>age;
cout<<"enter your height in meters:";
cin>>height;
cout<<"Monthly course-fee:";
cin>>fee;
cout<<"Are you currently enrolled (t/f):";
cin>>is_enrolled;
cout<<"=====Stndent Profile====="<<endl;
cout<<"Name:"<<name<<endl;
cout<<"Age:"<<age<<endl;
cout<<"Height:"<<height<<endl;
cout<<"Monthly course-fee:"<<fee<<endl;
if (is_enrolled=='t' || is_enrolled=='T')
cout<<"The student is currently enrolled";
else
cout<<"The student is not currently enrolled";
}