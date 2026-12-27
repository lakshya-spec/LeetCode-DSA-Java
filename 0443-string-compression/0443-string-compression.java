class Solution {
    public String convert(char[] chars){
        StringBuilder str = new StringBuilder("");
        for(int i =0; i<chars.length;i++){
            str.append(chars[i]);
        }
        return str.toString();
    };
    public int compress(char[] chars) {
        String Str = convert(chars);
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