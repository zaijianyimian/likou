package com.ming.likou.leetcode.p0056;

import java.util.ArrayList;
import java.util.Arrays;
import java.util.List;

class Solution {
    public int[][] merge(int[][] intervals) {
        List<int[]> ans = new ArrayList<>();
        Arrays.sort(intervals,(a,b) -> a[0] - b[0]);
        int[] tmp = {intervals[0][0],intervals[0][1]};
        for(int i = 1;i < intervals.length;i ++){
            int[] arr = intervals[i];
            if(arr[0] <= tmp[1]){
                tmp[1] = Math.max(arr[1],tmp[1]);
            }
            else{
                ans.add(tmp);
                tmp = arr;
            }
        }
        ans.add(tmp);
        return ans.toArray(new int[0][]);
    }
}