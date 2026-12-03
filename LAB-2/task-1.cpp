
#include <bits/stdc++.h>
using namespace std;

int main() {
    string cipher = "odroboewscdrolocdcwkbdmyxdbkmdzvkdpybwyeddrobo";

    for (int shift = 0; shift < 26; shift++) {
        string result = "";

        for (char c : cipher) {
            if (c >= 'a' && c <= 'z') {
                char decrypted = (c - 'a' - shift + 26) % 26 + 'a';
                result += decrypted;
            } else {
                result += c;
            }
        }

        cout << "Shift " << shift << ": " << result << endl;
    }

    return 0;
}
