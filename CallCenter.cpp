#include<iostream>
#include<string>
using namespace std;

const int MAX=5;
string cid[MAX],ctime[MAX];
int F=-1,R=-1;

void AddCall(){
    if ((F==(R+1)%MAX)){
       cout<<"Queue Overflows\n";   
    }
    else{
        string id,time;
        cout<<"Enter Customer Id: ";
        cin>>id;
        cout<<"Enter call time: ";
        cin>>time;
        if (F==-1)
           F=R=0;
        else
           R=(R+1) % MAX;
           cid[R]=id;
           ctime[R]=time;
           cout<<"Call added succesfully...\n";    
    }
}
void AnswerCall(){
    if (F==-1){
        cout<<"No calls\n";
    }
    else{
       cout<<"Answered call of Customer: "<<cid[F]<<endl;
       if (F==R)
          F=R=-1;
       else
        F=(F+1)%MAX;     
    }
}
void ViewQueue(){
    if (F==-1)
      cout<<"No calls in Queue \n";
    else if(R>=F){
     for(int i=F;i<=R;i++)
      cout<<cid[i]<<"("<<ctime[i]<<")"<<endl; 
    }
    else{
         for(int i=F;i<MAX;i++)
           cout<<cid[i]<<"("<<ctime[i]<<")"<<endl; 
       for(int i=0;i<=R;i++)
        cout<<cid[i]<<"("<<ctime[i]<<")"<<endl; 
    }
}
int main(){
    int ch;
    do{
        cout<<"1.AddCall\n";
        cout<<"2.AnswerCall \n";
        cout<<"3.ViewQueue\n";
        cout<<"4.Exit\n";
        cout<<"Enter an input: ";
        cin>>ch;
        switch(ch){
            case 1:AddCall();
            break;
            case 2:AnswerCall();
            break;
            case 3:ViewQueue();
            break;
            case 4:cout<<"Exiting...";
            break;
            default:cout<<"Invalid choice\n";
        }
        }
        while (ch!=4);
        return 0;
}
