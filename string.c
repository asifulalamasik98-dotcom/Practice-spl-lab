#include<stdio.h>
#include<string.h>
#include <ctype.h>
int main()
{
    char str[20];
    int count=0;
    int i=0;
    fgets(str,sizeof(str),stdin);
    while(str[i]!='\0')
    {
        if(str[i]>='a' && str[i]<='z')
        {
            str[i]=toupper(str[i]);
        }
        else
        {
            str[i]=tolower(str[i]);
        }
        i++;
    }
    printf("%s",str);
}