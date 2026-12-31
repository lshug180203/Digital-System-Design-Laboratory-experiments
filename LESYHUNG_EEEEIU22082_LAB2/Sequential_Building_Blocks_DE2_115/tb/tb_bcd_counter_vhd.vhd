-- tb_bcd_counter_vhd: Pure VHDL self-checking unit testbench for bcd_counter_vhd
library ieee;
use ieee.std_logic_1164.all;
use ieee.numeric_std.all;

entity tb_bcd_counter_vhd is
end entity tb_bcd_counter_vhd;

architecture sim of tb_bcd_counter_vhd is
  signal clk   : std_logic := '0';
  signal rst_n : std_logic := '0';
  signal clr   : std_logic := '0';
  signal en    : std_logic := '0';
  signal q     : std_logic_vector(3 downto 0);
  signal co    : std_logic;
  signal done  : boolean   := false;
begin
  clk <= not clk after 5 ns when not done else '0';

  dut : entity work.bcd_counter_vhd
    generic map (MAX => 9)
    port map (
      clk   => clk,
      rst_n => rst_n,
      clr   => clr,
      en    => en,
      q     => q,
      co    => co
    );

  stim : process
  begin
    rst_n <= '0';
    wait for 12 ns;
    rst_n <= '1';
    en    <= '1';

    for i in 1 to 10 loop
      wait until rising_edge(clk);
      wait for 1 ns;
      if i < 10 then
        assert unsigned(q) = to_unsigned(i, 4)
          report "ERROR: BCD increment mismatch" severity failure;
        if i = 9 then
          assert co = '1'
            report "ERROR: co must be '1' at MAX=9 when en='1'" severity failure;
          -- Verify co drops to '0' immediately if en drops to '0'
          en <= '0';
          wait for 2 ns;
          assert co = '0'
            report "ERROR: co must require en='1'" severity failure;
          en <= '1';
          wait for 1 ns;
        end if;
      else
        assert q = "0000"
          report "ERROR: BCD wrap at MAX=9 failed" severity failure;
      end if;
    end loop;

    assert co = '0' report "ERROR: co must be '0' after wrap" severity failure;

    -- Advance to 3 and test synchronous clear
    for i in 1 to 3 loop
      wait until rising_edge(clk);
    end loop;
    wait for 1 ns;
    assert q = "0011" report "ERROR: expected q=3 before clear" severity failure;

    clr <= '1';
    wait until rising_edge(clk);
    wait for 1 ns;
    clr <= '0';
    assert q = "0000" report "ERROR: synchronous clear failed" severity failure;

    report "bcd_counter_vhd: 0 errors -> PASS" severity note;
    done <= true;
    wait;
  end process;
end architecture sim;
