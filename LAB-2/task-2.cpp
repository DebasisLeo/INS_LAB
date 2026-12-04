#include <iostream>
#include <string>
using namespace std;

int main()
{
    string cipher = "af p xpkcaqvnpk pfg, af ipqe qpri, gauuikifc tpw, ceiri udvk tiki afgarxifrphni cd eao--\n"
                    "wvmd popkwn, hiqpvri du ear jvaql vfgikrcpfgafm du cei xkafqaxnir du xrwqedearcdkw pfg\n"
                    "du ear aopmafpcasi xkdhafmr afcd fit pkipr. ac tpr qdoudkcafm cd lfdt cepc au pfwceafm\n"
                    "epxxifig cd ringdf eaorinu hiudki cei opceiopcaqr du cei uaing qdvng hi qdoxnicinw tdklig dvc--\n"
                    "pfg edt rndtnw ac xkdqiigig, pfg edt odvfcpafdvr cei dhrcpqnir--ceiki tdvng pc niprc kiopaf dfi\n"
                    "mddg oafg cepc tdvng qdfcafvi cei kiripkqe";

   string key = "iztohndbeqrkglmacsvwfuypzz";

    cout << "Decrypted Text (Cipher-1):\n\n";

    for (size_t i = 0; i < cipher.length(); i++)
    {
        char c = cipher[i];
        if (c >= 'a' && c <= 'z')
        {
            cout << key[c - 'a'];
        }
        else
        {
            cout << c;
        }
    }

    cout << endl;

    return 0;
}