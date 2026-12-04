#include <string>
#include <sstream>
#include <vector>
#include <bits/stdc++.h>

#include "Puzzle01.hpp"

using namespace std; 

// Constructors 
Puzzle01::Puzzle01() : input("") {} 

Puzzle01::Puzzle01(string newinput) {
    input = newinput; 
}

// Getters 
string Puzzle01::getSolution(int puzzlepart) {
    stringstream ss(input); 
    string row; 

    int firstDigit = 0;
    int lastDigit = 0; 

    size_t posFirstDigit = string::npos; 
    size_t posLastDigit = 0; 

    bool first = true;  
    int sumDigits = 0; 
    
    while (ss.good()) { 
        getline(ss, row); 
        first = true; 
        stringstream ssrow(row); 
        string value; 

    }
    return to_string(sumDigits); 
}