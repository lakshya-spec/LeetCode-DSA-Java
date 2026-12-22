class Solution {
    public int countDigit(int num){
        int count = 0;
        while(num >0){
            int digit = num /10;
            num = digit;
            count++;
        }
        return count;

    }
    public int findNumbers(int[] nums) {
        int counter = 0;
        for(int i = 0; i<nums.length;i++){
            if(countDigit(nums[i])%2 == 0){
                counter++;
            }
        }
        return counter;
    }
}