#include <bits/stdc++.h>
using namespace std;

int main()
{
    string cipher = "aceah toz puvg vcdl omj puvg yudqecov, omj loj auum klu thmjuv hs klu zlcvu shv\n"
                    "zcbkg guovz, upuv zcmdu Icz vuwovroaeu jczoyyuovomdu omj qmubyudkuj vukqvm. klu\n"
                    "vcdluz lu loj avhqnlk aodr svhw Icz kvopuez loj mht audhwu o ehdoe eunumj, omj ck toz\n"
                    "yhyqeoveg auecupuj, tlokupuv klu hej sher wcnlk zog, klok klu Icee ok aon umj toz sqee hs\n"
                    "kqmmuez zkqssuj tckl kvuozqvu. omj cs klok toz mhk umhqnl shv sowu, kluvu toz oezh Icz\n"
                    "yvhehmnuj pcnhqv kh wovpue ok. kcwu thvu hm, aqk ck zuuwuj kh lopu eckkeu ussudk hm\n"
                    "wv. aonncmz. ok mcmukg lu toz wqdl klu zowu oz ok scskg. ok mcmukg-mcmu klug aunom kh\n"
                    "doee Icw tuee-yvuzuvpuj; aqk qmdlomnuj thqej lopu auum muovuv klu wovr. kluvu tuvu zhwu\n"
                    "klok zlhhr klucv luojz omj klhqnlk klcz toz khh wqdl hs o nhhj klcmn; ck zuuwuj qmsocv klok\n"
                    "omghmu zlhqej yhzzuzz (oyyovumkeg) yuvyukqoe ghqkl oz tuee oz (vuyqkujeg)\n"
                    "cmubloqzkcaeu tuoekl. ck tcee lopu kh au yocj shv, klug zocj. ck czm'k mokqvoe, omj kvhqaeu\n"
                    "tcee dhwu hs ck! aqk zh sov kvhqaeu loj mhk dhwu; omj oz wv. aonncmz toz numuvhqz tckl\n"
                    "Icz whmug, whzk yuhyeu tuvu tceecmn kh shvncpu lcw lcz hjjckcuz omj lcz nhhj shvkqmu. lu\n"
                    "vuwocmuj hm pczckcmn kuvwz tckl lcz vueokcpuz (ubduyk, hs dhqvzu, klu zodrpceeu-\n"
                    "aonncmzuz), omj lu loj womg juphkuj ojwcvuvz owhmn klu Ihaackz hs yhhv omj\n"
                    "qmcwyhvkomk sowcecuz. aqk lu loj mh dehzu svcumjz, qmkce zhwu hs lcz ghqmnuv dhqzcmz\n"
                    "aunom kh nvht qy. klu uejuzk hs kluzu, omj aceah'z sophqvcku, toz ghqmn svhjh aonncmz.\n"
                    "tlum aceah toz mcmukg-mcmu lu ojhykuj svhjh oz Icz lucv, omj avhqnlk lcw kh ecpu ok aon\n"
                    "umj; omj klu Ihyuz hs klu zodrpceeu- aonncmzuz tuvu scmoeeg jozluj. aceah omj svhjh\n"
                    "loyyumuj kh lopu klu zowu acvkljog, zuykuwauv 22mj. ghq loj aukkuv dhwu omj ecpu luvu,\n"
                    "svhjh wg eoj, zocj aceah hmu jog; omj klum tu dom dueuavoku hqv acvkljog-yovkcuz\n"
                    "dhwshvkoaeg khnukluv. ok klok kcwu svhjh toz zkcee cm lcz ktuumz, oz klu Ihaackz doeeuj klu\n"
                    "cvvuzyhmzcaeu ktumkcuz auktuum dlcejlhhj omj dhwcmn hs onu ok klcvkg-klvuu";

string key = "bxiclzyohdthngavukfwermzps";

    cout << "Decrypted Text (Cipher-2):\n\n";

    for (size_t i = 0; i < cipher.length(); i++)
    {
        char c = tolower(cipher[i]);
        if (c >= 'a' && c <= 'z')
        {
            cout << key[c - 'a'];
        }
        else
        {
            cout << cipher[i];
        }
    }

    cout << endl;

    return 0;
}