class Solution {
    public String toLowerCase(String s) {
        StringBuilder str = new StringBuilder("");
        for(int i = 0; i<s.length();i++){
            str.append(Character.toLowerCase(s.charAt(i)));
        }
        return str.toString();
        
    }
}