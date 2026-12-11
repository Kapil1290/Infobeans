class merge{
    public static void main(String args[]){
        int arr[] = {23,33,1,2,3,55,34};
        System.out.println("Helllo this is from my side");
        for(int i=0; i<arr.length-1; i++){
            int min = i+1;
            int j = i+1;
            while(j<arr.length-1){
                if(arr[min]>arr[j]){
                    min = j;
                    j++;
                }
            }
            int tem = arr[i];
            arr[i] = arr[min];
            arr[min] = tem;
        }
        for(int i: arr){
            System.out.println(i);
        }
    }
}