-- tb_seq1011_moore_vhd: Pure VHDL self-checking testbench for seq1011_moore_vhd
library ieee;
use ieee.std_logic_1164.all;
use ieee.numeric_std.all;

entity tb_seq1011_moore_vhd is
end entity tb_seq1011_moore_vhd;

architecture sim of tb_seq1011_moore_vhd is
  signal clk   : std_logic := '0';
  signal rst_n : std_logic := '0';
  signal en    : std_logic := '0';
  signal x     : std_logic := '0';
  signal z     : std_logic;
  signal state : std_logic_vector(2 downto 0);
  signal done  : boolean   := false;
begin
  clk <= not clk after 5 ns when not done else '0';

  dut : entity work.seq1011_moore_vhd
    port map (
      clk   => clk,
      rst_n => rst_n,
      en    => en,
      x     => x,
      z     => z,
      state => state
    );

  stim : process
    type bit_array is array (0 to 10) of std_logic;
    type int_array is array (0 to 10) of integer;
    constant bits   : bit_array := ('1', '0', '1', '1', '0', '1', '1', '1', '0', '1', '1');
    constant states : int_array := (1, 2, 3, 4, 2, 3, 4, 1, 2, 3, 4);
  begin
    rst_n <= '0';
    wait for 12 ns;
    rst_n <= '1';
    wait until rising_edge(clk);

    for i in 0 to 10 loop
      x  <= bits(i);
      en <= '1';
      wait until rising_edge(clk);
      wait for 1 ns;
      en <= '0';
      assert unsigned(state) = to_unsigned(states(i), 3)
        report "ERROR: VHDL Moore state mismatch" severity failure;
      if states(i) = 4 then
        assert z = '1' report "ERROR: VHDL Moore z='1' missing in S4" severity failure;
      else
        assert z = '0' report "ERROR: Unexpected z='1' outside S4" severity failure;
      end if;
      wait until rising_edge(clk);
    end loop;

    report "seq1011_moore_vhd: 11-bit overlapping pattern verified, 0 errors -> PASS" severity note;
    done <= true;
    wait;
  end process;
end architecture sim;
