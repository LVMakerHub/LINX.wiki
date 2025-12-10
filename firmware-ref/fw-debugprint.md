#  DebugPrint() 
Print debug data if debugging is enabled.

## Syntax 
 
```c++
DebugPrint(char c);
```

 

**c**  
 Debug string. 
 
 

**Note:**  DebugPrint() includes the following overloads in LINXDevice.cpp which are built on top of the above function. 
 
```c++
void DebugPrint(const char s[]);
``` 
 
```c++
void DebugPrint(unsigned char c);
``` 
 
```c++
void DebugPrint(int n);
``` 
 
```c++
void DebugPrint(unsigned int n);
``` 
 
```c++
void DebugPrint(long n);
``` 
 
```c++
void DebugPrint(unsigned long n);
``` 
 
```c++
void DebugPrint(long n, int base);
``` 
 
```c++
void DebugPrintln();
``` 
 
```c++
void DebugPrintln(char c);
``` 
 
```c++
void DebugPrintln(const char s[]);
``` 
 
```c++
void DebugPrintln(unsigned char c);
``` 
 
```c++
void DebugPrintln(int n);
``` 
 
```c++
void DebugPrintln(long n);
``` 
 
```c++
void DebugPrintln(unsigned long n);
``` 
 
```c++
void DebugPrintln(long n, int base);
```
 

## Returns

void
##  Related Links 

  * [Firmware Reference](firmware_start)

