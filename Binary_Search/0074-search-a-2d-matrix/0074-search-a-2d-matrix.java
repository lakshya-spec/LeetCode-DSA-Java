class Solution {
    public boolean searchMatrix(int[][] matrix, int target) {
        int m = matrix.length, n = matrix[0].length -1;
        int low = 0; 
        int high = (m*n)-1;
        while (low<=high){
            int mid = (low+high)/2;
            int row = mid/n, col = mid%n;
            if(matrix[row][col]== target){
                return true;
            }
            if(matrix[row][col]<target){
                low = mid+1;
            }else{
                high = mid -1;
            }

        }
        return false;
    }
}