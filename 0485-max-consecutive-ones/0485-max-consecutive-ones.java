class Solution {
    public int findMaxConsecutiveOnes(int[] nums) {
        int consOne = 0;
        int count = 0;
        for(int i=0;i<nums.length;i++){ 
            if(nums[i]==1){
                count++;
            }else{
                count=0;
            }
            if(consOne<count){
                consOne = count;
            }
        }
        return consOne;
    }
}