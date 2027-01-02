class Solution {
    public int dominantIndex(int[] nums) {
        int index = 0;
        int largest = Integer.MIN_VALUE;
        for(int i =0; i<nums.length; i++){
            if(nums[i]>largest){
                largest = nums[i];
                index =i;
            }
        }
        for(int i = 0; i<nums.length; i++){
            if(largest!=nums[i] && largest<2*nums[i]){
                return -1;
            }
        }
        return index;
    }
}