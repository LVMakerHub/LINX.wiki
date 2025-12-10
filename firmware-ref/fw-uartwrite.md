#  UartWrite() 
Write data to the specified UART channel.

## Syntax 
 
```c++
UartWrite(unsigned char channel, unsigned char numBytes, unsigned char* sendBuffer);
```

 

**channel**  
 The UART channel to write to. 
 
 
**numBytes**  
 The number of bytes to write. 
 

**sendBuffer**  
 A pointer to the first element of an unsigned char array that contains the data to write. 
 


**Note:** 
 
UartWrite() includes the following overloads in LINXDevice.cpp which are built on top of the above function. 
 
 
```c++
void UartWrite(unsigned char channel, char c);
``` 
 
```c++
void UartWrite(unsigned char channel, const char s[]);
``` 
 
```c++
void UartWrite(unsigned char channel, unsigned char c);
``` 
 
```c++
void UartWrite(unsigned char channel, int n);
``` 
 
```c++
void UartWrite(unsigned char channel, unsigned int n);
``` 
 
```c++
void UartWrite(unsigned char channel, long n);
``` 
 
```c++
void UartWrite(unsigned char channel, unsigned long n);
``` 
 
```c++
void UartWrite(unsigned char channel, long n, int base);
``` 
 
```c++
void UartWriteln(unsigned char channel);
``` 
 
```c++
void UartWriteln(unsigned char channel, char c);
``` 
 
```c++
void UartWriteln(unsigned char channel, const char s[]);
``` 
 
```c++
void UartWriteln(unsigned char channel, unsigned char c);
``` 
 
```c++
void UartWriteln(unsigned char channel, int n);
``` 
 
```c++
void UartWriteln(unsigned char channel, long n);
``` 
 
```c++
void UartWriteln(unsigned char channel, unsigned long n);
``` 
 
```c++
void UartWriteln(unsigned char channel, long n, int base);
``` 
 	

## Returns

int [status](fw-status)
##  Related Links 

  * [UartOpen()](fw-uartopen)
  * [UartSetBaudRate()](fw-uartsetbaudrate)
  * [UartGetBytesAvailable()](fw-uartgetbytesavailable)
  * [UartRead()](fw-uartread)
  * [UartWrite()](fw-uartwrite)
  * [UartClose()](fw-uartclose)

  * [Firmware Reference](firmware_start)

