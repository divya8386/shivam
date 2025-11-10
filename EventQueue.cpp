#include<iostream>
#include<string>
using namespace std;

string event[5];
int F=-1,R=-1,max_size=5;

void AddEvent(){
    if (R==max_size-1){
       cout<<"Queue Overflows\n";   
    }
    else{
        string name;
        cout<<"Enter Event Name: ";
        cin>>name;
        if (F==-1)
           F=R=0;
        else
           R++;
           event[R]=name;   
    }
}
void CancelEvent(){
    if (F==-1){
        cout<<"No events\n";
    }
    else{
       cout<<"Cancelled: "<<event[F]<<endl;
       if (F==R)
          F=R=-1;
       else
        F++;     
    }
}
void DisplayEvent(){
    if (F==-1)
      cout<<"No events to display\n";
    else 
     for(int i=F;i<=R;i++)
      cout<<event[i]<<endl; 
}
int main(){
    int ch;
    string more;
    do{
        cout<<"1.AddEvent\n";
        cout<<"2.CancelEvent\n";
        cout<<"3.DisplayEvent\n";
        cout<<"4.Exit\n";
        cout<<"Enter an input: ";
        cin>>ch;
        switch(ch){
            case 1:AddEvent();
            break;
            case 2:CancelEvent();
            break;
            case 3:DisplayEvent();
            break;
        }
        if (ch!=4){
            cout<<"Continue?Yes/No\n";
            cout<<"Enter an input:";
            cin>>more;
        }
    }
        while (ch!=4 &&(more=="yes"||more=="Yes"));
    
}