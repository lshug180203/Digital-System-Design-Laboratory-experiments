library ieee;
use ieee.std_logic_1164.all;
use ieee.numeric_std.all;

entity tb_bcd_counter_vhd is end entity;
architecture sim of tb_bcd_counter_vhd is
    signal clk   : std_logic := '0';
    signal rst_n : std_logic := '0';
    signal clr   : std_logic := '0';
    signal en    : std_logic := '0';
    signal q     : std_logic_vector(3 downto 0);
    signal co    : std_logic;
begin
    clk <= not clk after 5 ns;
    dut: entity work.bcd_counter_vhd
      generic map (MAX => 9)
      port map (clk => clk, rst_n => rst_n, clr => clr, en => en, q => q, co => co);
    stim: process
    begin
      rst_n <= '0'; wait for 12 ns; rst_n <= '1'; en <= '1';
      for i in 1 to 10 loop
        wait until rising_edge(clk); wait for 1 ns;
        if i < 10 then
          assert unsigned(q) = to_unsigned(i,4) report "BCD increment mismatch" severity error;
          if i = 9 then
            assert co = '1' report "carry should be high at MAX while en=1" severity error;
          end if;
        else
          assert q = "0000" report "BCD wrap at MAX mismatch" severity error;
        end if;
      end loop;
      assert co = '0' report "carry should be low after wrap" severity error;
      clr <= '1'; wait until rising_edge(clk); wait for 1 ns; clr <= '0';
      assert q = "0000" report "synchronous clear mismatch" severity error;
      report "PASS tb_bcd_counter_vhd" severity note;
      wait;
    end process;
end architecture sim;
