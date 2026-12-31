import java.util.Arrays;
class Solution {
    public int heightChecker(int[] heights) {
        int[] expected = new int[heights.length];
        for(int i = 0; i<=heights.length-1;i++){
            expected[i] = heights[i];
        }
        Arrays.sort(heights);
        int count = 0;
        for(int i=0; i<=heights.length-1; i++){
            if(heights[i]!= expected[i]){
                count++;
            }
        }
        return count;
    }
}