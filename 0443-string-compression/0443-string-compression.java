import java.util.Arrays;
class Solution {
    public int compress(char[] chars) {
        String Str = String.valueOf(chars);
        String newStr = "";
        for(int i =0; i<Str.length(); i++){
            Integer count = 1;
            while(i<Str.length()-1 && Str.charAt(i)== Str.charAt(i+1)){
                count++;
                i++;
            }
            newStr += Str.charAt(i);
            if(count>1){
                newStr+=count.toString();
            }
        }
        for(int i =0; i<newStr.length();i++){
            chars[i]= newStr.charAt(i);
        }
        return newStr.length();
    }
}