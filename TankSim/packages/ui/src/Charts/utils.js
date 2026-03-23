function adjustAxes(axis, t) {
  if (t + 0.04 > axis.max){
    axis.max = t + 0.04;
    if (t - 2 >= 0){
      axis.min = t - 2;
    }
  }
}
