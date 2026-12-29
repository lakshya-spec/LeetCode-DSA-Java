class Solution {
    public static int maxElement(int[] arr){
        int largest = 0;
        for(int i =0; i<arr.length; i++){
            if(largest<arr[i]){
                largest = arr[i];
            }
        }
        return largest;
    }
    public List<Boolean> kidsWithCandies(int[] candies, int extraCandies) {
        List<Boolean> result = new ArrayList<>();
        int maxElement = maxElement(candies);
        for(int i=0; i<candies.length;i++){
            if(candies[i]+extraCandies>=maxElement){
                result.add(true);
            }else{
                result.add(false);
            }
        }
        return result;
    }
}