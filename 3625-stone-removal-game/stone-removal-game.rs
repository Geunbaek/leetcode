impl Solution {
    pub fn can_alice_win(n: i32) -> bool {
        let mut turn = 0;
        let mut cnt: i32 = 10;
        let mut total = n;

        while (total > 0) {
            if total < cnt {
                break;
            }
            total -= cnt;
            turn = (turn + 1) % 2;
            cnt -= 1;
        }
        if turn == 0 { false } else { true }
    }
}